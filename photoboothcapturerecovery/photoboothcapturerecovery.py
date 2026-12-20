import logging

from photobooth.plugins import hookimpl
from photobooth.plugins.base_plugin import BasePlugin

from .config import PhotoboothCaptureRecoveryConfig

logger = logging.getLogger(__name__)

VERSION = "0.1.2"

_active_config = None


def get_recovery_config():
    return _active_config


class Photoboothcapturerecovery(
    BasePlugin[PhotoboothCaptureRecoveryConfig]
):

    def __init__(self):
        super().__init__()
        self._config = PhotoboothCaptureRecoveryConfig()

    @hookimpl
    def photobooth_plugin_config(self):
        return PhotoboothCaptureRecoveryConfig

    @hookimpl
    def photobooth_plugin_loaded(
        self, config: PhotoboothCaptureRecoveryConfig
    ):
        global _active_config

        self._config = config
        _active_config = config

        logger.info(
            "[CaptureRecovery] Configuration loaded."
        )

    @hookimpl
    def start(self):
        global _active_config

        _active_config = self._config

        if not self._config.common.plugin_enabled:
            logger.info("[CaptureRecovery] Disabled.")
            return

        logger.info(
            "[CaptureRecovery] v%s started.",
            VERSION,
        )

    @hookimpl
    def stop(self):
        global _active_config

        _active_config = None

        logger.info("[CaptureRecovery] Stopped.")
