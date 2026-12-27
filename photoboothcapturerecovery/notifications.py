"""Native frontend notifications for Photobooth Capture Recovery."""

import logging

logger = logging.getLogger(__name__)

NOTIFICATION_STYLES = {
    "retry":       ("warning", "refresh"),
    "previous":    ("info", "photo_camera"),
    "replacement": ("info", "image"),
    "empty":       ("warning", "warning"),
    "recovery":    ("info", "photo_camera"),
    "manual":      ("warning", "refresh"),
    "abort":       ("negative", "error"),
}


def notify(config, event: str, *, include_recovery=False,
           media_type="collage") -> bool:
    """Send a notification without interrupting the capture workflow."""

    if not config.common.plugin_enabled:
        return False

    settings = (
        config.single_image
        if media_type == "image"
        else config.collage
    )

    if not settings.enabled or not settings.show_notification:
        return False

    if event not in NOTIFICATION_STYLES:
        logger.warning(
            "[CaptureRecovery] Unknown notification: %s", event
        )
        return False

    message = getattr(config.notifications, event)

    # An empty string explicitly disables this notification.
    recovery_message = (
        config.notifications.recovery
        if include_recovery and event != "recovery"
        else ""
    )

    if message == "" and recovery_message == "":
        return False

    color, icon = NOTIFICATION_STYLES[event]

    # None selects the default text in the frontend language.
    if message is None:
        message_key = f"capture_recovery.{event}"
        context_data = {}
    else:
        message_key = "capture_recovery.custom_message"
        context_data = {"message": message}

    if recovery_message != "":
        context_data.update({
            "recovery_combined": "1",
            "primary_enabled": "0" if message == "" else "1",
            "recovery_default": "1" if recovery_message is None else "0",
            "recovery_message": recovery_message or "",
        })

        if message == "":
            color, icon = NOTIFICATION_STYLES["recovery"]

    try:
        from photobooth.services.sse import sse_service
        from photobooth.services.sse.sse_ import (
            SseEventTranslateableFrontendNotification,
        )

        sse_service.dispatch_event(
            SseEventTranslateableFrontendNotification(
                message_key=message_key,
                context_data=context_data,
                color=color,
                icon=icon,
            )
        )

        logger.debug(
            "[CaptureRecovery] Notification sent: %s", event
        )
        return True

    except Exception:
        logger.exception(
            "[CaptureRecovery] Notification failed: %s", event
        )
        return False
