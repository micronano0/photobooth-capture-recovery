from threading import Condition
from uuid import uuid4


class ManualRecovery:
    VALID_DECISIONS = ("retry", "skip", "abort")

    def __init__(self):
        self._condition = Condition()
        self._stopping = False
        self._allowed_decisions = self.VALID_DECISIONS
        self._request_id = None
        self._decision = None

    def begin(self, media_type="collage"):
        with self._condition:
            if self._stopping:
                raise RuntimeError("Manual recovery is stopping")

            if self._request_id is not None:
                raise RuntimeError(
                    "Manual recovery already active"
                )

            if media_type == "image":
                self._allowed_decisions = ("retry", "abort")
            else:
                self._allowed_decisions = self.VALID_DECISIONS

            self._request_id = uuid4().hex
            self._decision = None

            return self._request_id

    def status(self):
        with self._condition:
            return {
                "active": (
                    self._request_id is not None
                    and self._decision is None
                ),
                "request_id": self._request_id,
                "allowed_decisions": list(self._allowed_decisions),
            }

    def submit(self, request_id, decision):
        if decision not in self.VALID_DECISIONS:
            raise ValueError("Invalid manual decision")

        with self._condition:
            if (
                self._request_id is None
                or request_id != self._request_id
                or self._decision is not None
            ):
                return False

            if decision not in self._allowed_decisions:
                return False

            self._decision = decision
            self._condition.notify_all()

            return True

    def wait(self, request_id):
        with self._condition:
            if request_id != self._request_id:
                return "abort"

            self._condition.wait_for(
                lambda: (
                    self._decision is not None
                    or self._request_id != request_id
                )
            )

            if self._request_id != request_id:
                return "abort"

            decision = self._decision
            self._request_id = None
            self._decision = None

            return decision

    def resume(self):
        with self._condition:
            self._stopping = False

    def shutdown(self):
        with self._condition:
            self._stopping = True
            self._request_id = None
            self._decision = None
            self._condition.notify_all()

    def cancel(self):
        with self._condition:
            self._request_id = None
            self._decision = None
            self._condition.notify_all()


manual_recovery = ManualRecovery()
