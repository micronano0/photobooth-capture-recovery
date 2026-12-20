from pathlib import Path
from uuid import uuid4
from photobooth import PATH_PROCESSED
from photobooth.database.models import Mediaitem
from photobooth.utils.helper import filename_str_time
from photobooth.services.config.groups.actions import CollageConfigurationSet, SingleImageProcessing
from photobooth.services.config.models.frameoverlay import FrameOverlay
from photobooth.services.config.models.models import PluginFilters
from photobooth.services.mediaprocessing.processes import process_and_generate_collage

import logging

from photobooth.services.processor.collage import (
    JobModelCollage,
)
from photobooth.services.processor.models import (
    UiCaptureDefinition,
)

from .recovery import CaptureRecovery, RecoveryAction
from .exceptions import CaptureRecoveryError
from .slots import CollageSlots, SlotState


logger = logging.getLogger(__name__)


class RecoveryCollageProcessor(JobModelCollage):

    def __init__(
        self,
        configuration_set,
        acquisition_service,
        recovery_config,
    ):
        configuration_set = configuration_set.model_copy(
            deep=True
        )

        self.recovery = CaptureRecovery(
            recovery_config.model_copy(deep=True)
        )

        self.recovery_slots = CollageSlots(
            configuration_set.processing.merge_definition
        )

        self._last_capture_successful = False

        super().__init__(
            configuration_set,
            acquisition_service,
        )

    @property
    def total_captures_to_take(self):
        return self.recovery_slots.total

    @property
    def captures_taken(self):
        return self.recovery_slots.completed

    @property
    def remaining_captures_to_take(self):
        return self.recovery_slots.remaining

    @property
    def actual_captures_taken(self):
        return self.recovery_slots.captured

    @property
    def captures_definition(self):
        slot = self.recovery_slots.current

        if slot is None:
            return None

        definition = slot.definition

        return UiCaptureDefinition(
            definition.description,
            width=definition.width,
            height=definition.height,
        )

    def sm_cond_all_captures_done(self):
        return self.recovery_slots.finished

    def sm_cond_ask_user_for_approval(self):
        return (
            self._last_capture_successful
            and super().sm_cond_ask_user_for_approval()
        )

    def on_enter_capture(self):
        from photobooth.services.processor.models import (
            Capture,
            CaptureSet,
        )

        self._last_capture_successful = False
        self._recovery_pending_action = None

        definition = self.captures_definition
        assert definition is not None

        try:
            filepath = (
                self._acquisition_service
                .wait_for_recovery_still_file()
            )

        except CaptureRecoveryError as exc:
            logger.warning(
                "[CaptureRecovery] Camera capture failed: %s",
                exc,
            )

            self._recovery_wait_notified = False

            def notify_camera_wait():
                self._recovery_wait_notified = True

            retry_safe = exc.retry_safe

            if (
                not retry_safe
                and self.recovery.failures
                < self.recovery.config.retry.max_retries
            ):
                logger.info(
                    "[CaptureRecovery] Checking camera before retry"
                )

                retry_safe = (
                    self._acquisition_service
                    .wait_for_recovery_camera_ready(
                        timeout=15.0,
                        on_wait=notify_camera_wait,
                    )
                )

            decision = self.handle_capture_failure(
                retry_safe=retry_safe
            )
            self._recovery_pending_action = decision.action

            logger.info(
                "[CaptureRecovery] Selected action: %s",
                decision.action.value,
            )

            return

        captureset = CaptureSet(
            [
                Capture(
                    filepath,
                    target_width=definition.width,
                    target_height=definition.height,
                )
            ]
        )

        self._capture_sets.append(captureset)

        self.recovery_slots.complete(
            SlotState.CAPTURED,
            filepath,
        )

        self.recovery.capture_succeeded(filepath)
        self._last_capture_successful = True

        logger.info(
            "[CaptureRecovery] Capture successful: %s",
            filepath,
        )

    def on_exit_approval(self, event):
        if event == self._status_sm.reject:
            captured_slots = [
                slot
                for slot in self.recovery_slots.slots
                if slot.state == SlotState.CAPTURED
            ]

            if captured_slots:
                self.recovery_slots.reject_capture(
                    captured_slots[-1].index
                )

        super().on_exit_approval(event)

        self.recovery.previous_photo = (
            self.recovery_slots.previous_photo
        )

        self._last_capture_successful = False

    def handle_capture_failure(self, *, retry_safe=True):
        self._last_capture_successful = False

        decision = self.recovery.capture_failed(retry_safe=retry_safe)

        logger.warning(
            "[CaptureRecovery] Slot %s, failure %s, action %s",
            self.recovery_slots.current.index + 1,
            decision.failures,
            decision.action.value,
        )

        fallback_states = {
            RecoveryAction.REPLACEMENT: SlotState.REPLACEMENT,
            RecoveryAction.PREVIOUS: SlotState.PREVIOUS,
            RecoveryAction.EMPTY: SlotState.EMPTY,
        }

        if decision.action in fallback_states:
            self.recovery_slots.complete(
                fallback_states[decision.action],
                decision.image,
            )

            self.recovery.slot_completed()

        return decision

    def apply_manual_decision(self, decision):
        if self._recovery_pending_action != RecoveryAction.MANUAL:
            raise RuntimeError("No manual recovery decision pending")

        if decision == "retry":
            self.recovery.manual_retry()
            action = RecoveryAction.RETRY

        elif decision == "skip":
            self.recovery_slots.complete(SlotState.EMPTY)
            self.recovery.slot_completed()
            action = RecoveryAction.EMPTY

        elif decision == "abort":
            action = RecoveryAction.ABORT

        else:
            raise ValueError(
                f"Invalid manual recovery decision: {decision}"
            )

        self._recovery_pending_action = action

        logger.info(
            "[CaptureRecovery] Manual decision: %s",
            decision,
        )

        return action

    def on_enter_completed(self):

        ## PHASE 1:
        # postprocess each capture individually
        captures_to_process = [capture_set.captures[0] for capture_set in self._capture_sets]
        # list only captured_images from merge_definition (excludes predefined)
        if not self.recovery_slots.finished:
            raise RuntimeError("Collage contains pending slots")

        captured_slots = [
            slot for slot in self.recovery_slots.slots
            if slot.state == SlotState.CAPTURED
        ]

        if [item.filepath for item in captures_to_process] != [
            slot.filepath for slot in captured_slots
        ]:
            raise RuntimeError("Capture and slot assignment mismatch")

        merge_definition_capture_only = [
            slot.definition for slot in captured_slots
        ]
        phase1_mediaitems: list[Mediaitem] = []

        for index, capture_to_process in enumerate(captures_to_process):
            logger.info(f"postprocessing capture: {capture_to_process=}")

            _config = SingleImageProcessing(
                remove_background=self._configuration_set.processing.capture_remove_background,
                fill_background_enable=self._configuration_set.processing.capture_fill_background_enable,
                fill_background_color=self._configuration_set.processing.capture_fill_background_color,
                img_background_enable=self._configuration_set.processing.capture_img_background_enable,
                img_background_file=self._configuration_set.processing.capture_img_background_file,
                texts_enable=False,
                img_frame=FrameOverlay(enable=False),
                image_filter=merge_definition_capture_only[index].image_filter if index is not None else PluginFilters("original"),
            )

            mediaitem = self.complete_phase1image(
                capture_to_process.filepath,
                self._configuration_set.jobcontrol.show_individual_captures_in_gallery,
                _config,
            )
            phase1_mediaitems.append(mediaitem)

            self.recovery_slots.relocate_capture(
                capture_to_process.filepath,
                mediaitem.captured_original,
            )

            logger.info(f"capture {mediaitem=} successful")

        processing = self._configuration_set.processing.model_copy(
            deep=True
        )

        processing.merge_definition = (
            self.recovery_slots.build_merge_definition()
        )

        ## PHASE 2:
        # postprocess job as whole, create collage of single images, video...
        logger.info("start postprocessing phase 2")

        original_filenamepath = Path(filename_str_time()).with_suffix(".jpg")
        phase2_mediaitem = Mediaitem(
            id=uuid4(),
            job_identifier=self._job_identifier,
            media_type=self._media_type,
            processed=Path(PATH_PROCESSED, original_filenamepath),
            pipeline_config=processing.model_dump(mode="json"),
        )

        process_and_generate_collage([item.processed for item in phase1_mediaitems], phase2_mediaitem)

        assert phase2_mediaitem.processed.is_file()

        # out to db/ui
        self.set_results([*phase1_mediaitems, phase2_mediaitem], phase2_mediaitem.id)

