import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import Mock, patch

import photobooth.application

from photoboothcapturerecovery.config import (
    PhotoboothCaptureRecoveryConfig,
)
from photoboothcapturerecovery.image_processor import (
    RecoveryImageProcessor,
    JobModelImage,
)
from photoboothcapturerecovery.exceptions import (
    CaptureRecoveryError,
)
from photoboothcapturerecovery.recovery import RecoveryAction
from photoboothcapturerecovery.manual import ManualRecovery


class ImageRecoveryTests(unittest.TestCase):

    def setUp(self):
        self.temp = TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)

        self.photo = Path(self.temp.name) / "test.jpg"
        self.photo.write_bytes(b"simulated photo")

        self.config = PhotoboothCaptureRecoveryConfig()

        self.config.common.plugin_enabled = True
        self.config.single_image.enabled = True
        self.config.single_image.max_retries = 2
        self.config.single_image.fallback_mode = "manual"

        self.camera = Mock()
        self.camera.wait_for_recovery_camera_ready.return_value = True

    def processor(self):
        def fake_init(obj, configuration_set, acquisition_service):
            obj._acquisition_service = acquisition_service
            obj._capture_sets = []

        with patch.object(
            JobModelImage, "__init__", fake_init
        ):
            return RecoveryImageProcessor(
                configuration_set=Mock(),
                acquisition_service=self.camera,
                recovery_config=self.config,
            )

    def fail(self, processor, retry_safe=True):
        self.camera.wait_for_recovery_still_file.side_effect = (
            CaptureRecoveryError(
                "Simulated capture failure",
                retry_safe=retry_safe,
            )
        )
        processor.on_enter_capture()
        return processor._recovery_pending_action

    def succeed(self, processor):
        self.camera.wait_for_recovery_still_file.side_effect = None
        self.camera.wait_for_recovery_still_file.return_value = (
            self.photo
        )
        processor.on_enter_capture()

    def test_01_successful_capture(self):
        p = self.processor()
        self.succeed(p)

        self.assertEqual(len(p._capture_sets), 1)
        self.assertTrue(p.sm_cond_all_captures_done())
        self.assertIsNone(p._recovery_pending_action)

    def test_02_automatic_retry(self):
        p = self.processor()

        self.assertEqual(self.fail(p), RecoveryAction.RETRY)
        self.assertEqual(p.recovery.failures, 1)
        self.assertFalse(p.sm_cond_all_captures_done())
        self.assertEqual(len(p._capture_sets), 0)

    def test_03_success_after_retry(self):
        p = self.processor()

        self.fail(p)
        self.succeed(p)

        self.assertEqual(p.recovery.failures, 0)
        self.assertEqual(len(p._capture_sets), 1)
        self.assertIsNone(p._recovery_pending_action)

    def test_04_retry_limit(self):
        p = self.processor()

        self.assertEqual(self.fail(p), RecoveryAction.RETRY)
        self.assertEqual(self.fail(p), RecoveryAction.RETRY)
        self.assertEqual(self.fail(p), RecoveryAction.MANUAL)
        self.assertEqual(len(p._capture_sets), 0)

    def test_05_manual_retry(self):
        p = self.processor()

        for _ in range(3):
            self.fail(p)

        self.assertEqual(
            p.apply_manual_decision("retry"),
            RecoveryAction.RETRY,
        )
        self.assertEqual(p.recovery.failures, 0)

        self.succeed(p)
        self.assertTrue(p.sm_cond_all_captures_done())

    def test_06_manual_abort(self):
        p = self.processor()

        for _ in range(3):
            self.fail(p)

        self.assertEqual(
            p.apply_manual_decision("abort"),
            RecoveryAction.ABORT,
        )
        self.assertEqual(len(p._capture_sets), 0)

    def test_07_automatic_abort(self):
        self.config.single_image.max_retries = 0
        self.config.single_image.fallback_mode = "abort"

        p = self.processor()

        self.assertEqual(self.fail(p), RecoveryAction.ABORT)

    def test_08_camera_recovered(self):
        p = self.processor()

        self.assertEqual(
            self.fail(p, retry_safe=False),
            RecoveryAction.RETRY,
        )
        self.camera.wait_for_recovery_camera_ready.assert_called_once()

    def test_09_camera_not_ready(self):
        self.camera.wait_for_recovery_camera_ready.return_value = False

        p = self.processor()

        self.assertEqual(
            self.fail(p, retry_safe=False),
            RecoveryAction.MANUAL,
        )

    def test_10_independent_configuration(self):
        self.config.collage.max_retries = 5
        self.config.single_image.max_retries = 1

        p = self.processor()

        self.assertEqual(self.fail(p), RecoveryAction.RETRY)
        self.assertEqual(self.fail(p), RecoveryAction.MANUAL)
        self.assertEqual(self.config.collage.max_retries, 5)

    def test_11_image_skip_rejected(self):
        manual = ManualRecovery()
        request = manual.begin("image")

        self.assertEqual(
            manual.status()["allowed_decisions"],
            ["retry", "abort"],
        )

        self.assertFalse(manual.submit(request, "skip"))
        self.assertTrue(manual.submit(request, "abort"))
        self.assertEqual(manual.wait(request), "abort")

    def test_12_collage_skip_preserved(self):
        manual = ManualRecovery()
        request = manual.begin("collage")

        self.assertEqual(
            manual.status()["allowed_decisions"],
            ["retry", "skip", "abort"],
        )

        self.assertTrue(manual.submit(request, "skip"))
        self.assertEqual(manual.wait(request), "skip")


if __name__ == "__main__":
    unittest.main(verbosity=2)
