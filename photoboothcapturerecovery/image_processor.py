"""Capture recovery for single image jobs."""

import logging

from photobooth.services.processor.image import JobModelImage
from photobooth.services.processor.models import Capture, CaptureSet

from .exceptions import CaptureRecoveryError
from .recovery import CaptureRecovery, RecoveryAction

logger = logging.getLogger(__name__)


class RecoveryImageProcessor(JobModelImage):

    def __init__(
        self,
        configuration_set,
        acquisition_service,
        recovery_config,
    ):
        self.recovery = CaptureRecovery(
            recovery_config.model_copy(deep=True),
            media_type="image",
        )

        self._recovery_pending_action = None

        super().__init__(
            configuration_set,
            acquisition_service,
        )

    def on_enter_capture(self):
        self._recovery_pending_action = None

        try:
            filepath = (
                self._acquisition_service
                .wait_for_recovery_still_file()
            )

        except CaptureRecoveryError as exc:
            logger.warning(
                "[CaptureRecovery] Image capture failed "
                "(failure %s): %s",
                self.recovery.failures + 1,
                exc,
            )

            retry_safe = exc.retry_safe

            if (
                not retry_safe
                and self.recovery.failures
                < self.recovery.settings.max_retries
            ):
                retry_safe = (
                    self._acquisition_service
                    .wait_for_recovery_camera_ready(
                        timeout=15.0
                    )
                )

            decision = self.recovery.capture_failed(
                retry_safe=retry_safe
            )

            action = decision.action

            self._recovery_pending_action = action

            logger.info(
                "[CaptureRecovery] Image recovery action: %s",
                action.value,
            )

            return

        self._capture_sets.append(
            CaptureSet([Capture(filepath)])
        )

        self.recovery.capture_succeeded(filepath)

        logger.info(
            "[CaptureRecovery] Image capture successful: %s",
            filepath,
        )

    def apply_manual_decision(self, decision):
        if self._recovery_pending_action != RecoveryAction.MANUAL:
            raise RuntimeError(
                "No manual image recovery decision pending"
            )

        if decision == "retry":
            self.recovery.manual_retry()
            action = RecoveryAction.RETRY

        elif decision == "abort":
            action = RecoveryAction.ABORT

        else:
            raise ValueError(
                f"Invalid manual decision: {decision}"
            )

        self._recovery_pending_action = action

        logger.info(
            "[CaptureRecovery] Manual image decision: %s",
            action.value,
        )

        return action
