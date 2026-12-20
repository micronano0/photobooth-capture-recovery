from enum import Enum
from pathlib import Path
from threading import Condition
from uuid import uuid4


class RequestState(str, Enum):
    PENDING = "pending"
    RUNNING = "running"
    SUCCESS = "success"
    FAILED = "failed"
    CANCELLED = "cancelled"


class CaptureRequestTracker:

    TERMINAL_STATES = frozenset({
        RequestState.SUCCESS,
        RequestState.FAILED,
        RequestState.CANCELLED,
    })

    def __init__(self):
        self.id = uuid4()
        self._condition = Condition()
        self._state = RequestState.PENDING
        self._filepath = None
        self._error = None
        self._retry_safe = False

    @property
    def state(self):
        with self._condition:
            return self._state

    @property
    def filepath(self):
        with self._condition:
            return self._filepath

    @property
    def error(self):
        with self._condition:
            return self._error

    @property
    def finished(self):
        with self._condition:
            return self._state in self.TERMINAL_STATES

    def start(self):
        with self._condition:
            if self._state != RequestState.PENDING:
                return False

            self._state = RequestState.RUNNING
            self._condition.notify_all()
            return True

    def succeed(self, filepath):
        with self._condition:
            if self._state != RequestState.RUNNING:
                return False

            filepath = Path(filepath)

            if not filepath.is_file():
                raise FileNotFoundError(filepath)

            self._filepath = filepath
            self._state = RequestState.SUCCESS
            self._condition.notify_all()
            return True

    def fail(self, error, *, retry_safe=False):
        with self._condition:
            if self._state != RequestState.RUNNING:
                return False

            self._error = error
            self._retry_safe = bool(retry_safe)
            self._state = RequestState.FAILED
            self._condition.notify_all()
            return True

    @property
    def retry_safe(self):
        with self._condition:
            return (
                self._state == RequestState.CANCELLED
                or (
                    self._state == RequestState.FAILED
                    and self._retry_safe
                )
            )

    def cancel(self):
        with self._condition:
            if self._state != RequestState.PENDING:
                return False

            self._state = RequestState.CANCELLED
            self._condition.notify_all()
            return True

    def wait(self, timeout=None):
        with self._condition:
            self._condition.wait_for(
                lambda: self._state in self.TERMINAL_STATES,
                timeout=timeout,
            )

            return self._state
