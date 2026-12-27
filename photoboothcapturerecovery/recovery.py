from dataclasses import dataclass
from enum import Enum
from pathlib import Path


class RecoveryAction(str, Enum):
    RETRY = "retry"
    REPLACEMENT = "replacement"
    PREVIOUS = "previous"
    EMPTY = "empty"
    MANUAL = "manual"
    ABORT = "abort"


@dataclass(frozen=True)
class RecoveryDecision:
    action: RecoveryAction
    failures: int
    image: Path | None = None


class CaptureRecovery:
    def __init__(self, config, media_type="collage"):
        self.config = config
        self.media_type = media_type
        self.settings = (
            config.single_image
            if media_type == "image"
            else config.collage
        )
        self.failures = 0
        self.previous_photo: Path | None = None

    def capture_succeeded(self, filepath: Path):
        self.previous_photo = Path(filepath)
        self.failures = 0

    def slot_completed(self):
        self.failures = 0

    def manual_retry(self):
        self.failures = 0

    def capture_failed(self, *, retry_safe=True) -> RecoveryDecision:
        self.failures += 1

        if not self.config.common.plugin_enabled or not self.settings.enabled:
            return RecoveryDecision(
                RecoveryAction.ABORT,
                self.failures,
            )

        if retry_safe and self.failures <= self.settings.max_retries:
            return RecoveryDecision(
                RecoveryAction.RETRY,
                self.failures,
            )

        mode = self.settings.fallback_mode

        if mode == "replacement":
            image = self.settings.replacement_image

            if image and Path(image).is_file():
                return RecoveryDecision(
                    RecoveryAction.REPLACEMENT,
                    self.failures,
                    Path(image),
                )

            return RecoveryDecision(
                RecoveryAction.EMPTY,
                self.failures,
            )

        if mode == "previous":
            if (
                self.previous_photo
                and self.previous_photo.is_file()
            ):
                return RecoveryDecision(
                    RecoveryAction.PREVIOUS,
                    self.failures,
                    self.previous_photo,
                )

            return RecoveryDecision(
                RecoveryAction.EMPTY,
                self.failures,
            )

        return RecoveryDecision(
            RecoveryAction(mode),
            self.failures,
        )
