from typing import Literal

from pydantic import BaseModel, Field, FilePath, model_validator
from pydantic_settings import SettingsConfigDict

from photobooth import CONFIG_PATH
from photobooth.services.config.baseconfig import BaseConfig


class Common(BaseModel):
    plugin_enabled: bool = Field(
        default=False,
        title="Enable Capture Recovery",
        description="Enable recovery of failed image and collage captures.",
    )


class RetrySettings(BaseModel):
    max_retries: int = Field(
        default=2,
        ge=0,
        le=10,
        title="Automatic retries",
        description="Number of additional capture attempts per photo.",
    )

    retry_delay: float = Field(
        default=2.0,
        ge=0,
        le=30,
        title="Retry delay",
        description="Waiting time in seconds before retrying.",
    )


    show_notification: bool = Field(
        default=True,
        title="Show notification",
        description="Notify the user when a capture fails.",
    )


class SingleImageEnabledSettings(BaseModel):
    enabled: bool = Field(
        default=False,
        title="Enable single image recovery",
        description="Enable recovery of failed single image captures.",
    )

class SingleImageRecoverySettings(
    RetrySettings, SingleImageEnabledSettings
):
    fallback_mode: Literal["manual", "abort"] = Field(
        default="manual",
        title="Fallback mode",
        description=(
            "Action after all automatic retries have failed: "
            "manual = wait for user input; "
            "abort = abort image capture."
        ),
    )


class FallbackSettings(BaseModel):
    mode: Literal[
        "replacement",
        "previous",
        "empty",
        "manual",
        "abort",
    ] = Field(
        default="manual",
        title="Fallback mode",
        description=(
            "Action after all automatic retries have failed: "
            "replacement = use selected image; "
            "previous = reuse previous successful photo; "
            "empty = leave slot empty; "
            "manual = wait for user input; "
            "abort = abort collage."
        ),
    )

    replacement_image: FilePath | None = Field(
        default=None,
        title="Replacement image",
        description="Image used in replacement mode.",
        json_schema_extra={
            "list_api": "/api/admin/enumerate/userfiles"
        },
    )


class CollageEnabledSettings(BaseModel):
    enabled: bool = Field(
        default=True,
        title="Enable collage recovery",
        description="Enable recovery of failed collage captures.",
    )


class CollageRecoverySettings(
    RetrySettings, CollageEnabledSettings
):
    fallback_mode: Literal[
        "replacement",
        "previous",
        "empty",
        "manual",
        "abort",
    ] = Field(
        default="manual",
        title="Fallback mode",
        description=(
            "Action after all automatic retries have failed: "
            "replacement = use selected image; "
            "previous = reuse previous successful photo; "
            "empty = leave slot empty; "
            "manual = wait for user input; "
            "abort = abort collage."
        ),
    )

    replacement_image: FilePath | None = Field(
        default=None,
        title="Replacement image",
        description="Image used in replacement mode.",
        json_schema_extra={
            "list_api": "/api/admin/enumerate/userfiles"
        },
    )


class NotificationSettings(BaseModel):
    retry: str | None = Field(
        default=None,
        title="Retry message",
        description="Use null for the automatic language default. Leave empty to disable this message.",
    )

    previous: str | None = Field(
        default=None,
        title="Previous photo message",
        description="Use null for the automatic language default. Leave empty to disable this message.",
    )

    replacement: str | None = Field(
        default=None,
        title="Replacement image message",
        description="Use null for the automatic language default. Leave empty to disable this message.",
    )

    empty: str | None = Field(
        default=None,
        title="Empty slot message",
        description="Use null for the automatic language default. Leave empty to disable this message.",
    )

    recovery: str | None = Field(
        default=None,
        title="Camera recovery message",
        description="Use null for the automatic language default. Leave empty to disable this message.",
    )

    manual: str | None = Field(
        default=None,
        title="Manual retry message",
        description="Use null for the automatic language default. Leave empty to disable this message.",
    )

    abort: str | None = Field(
        default=None,
        title="Abort message",
        description="Use null for the automatic language default. Leave empty to disable this message.",
    )


class PhotoboothCaptureRecoveryConfig(BaseConfig):
    model_config = SettingsConfigDict(
        title="Photobooth Capture Recovery",
        json_file=f"{CONFIG_PATH}photoboothcapturerecovery.json",
    )

    common: Common = Field(default_factory=Common)

    single_image: SingleImageRecoverySettings = Field(
        default_factory=SingleImageRecoverySettings,
        title="Single Image Recovery",
    )

    collage: CollageRecoverySettings = Field(
        default_factory=CollageRecoverySettings,
        title="Collage Recovery",
    )

    notifications: NotificationSettings = Field(
        default_factory=NotificationSettings,
        title="Notifications",
    )

    @model_validator(mode="before")
    @classmethod
    def migrate_legacy_config(cls, data):
        if not isinstance(data, dict):
            return data

        data = dict(data)

        if "collage" not in data:
            retry = data.get("retry") or {}
            fallback = data.get("fallback") or {}

            data["collage"] = {
                "enabled": True,
                **retry,
                "fallback_mode": fallback.get("mode", "manual"),
                "replacement_image": fallback.get(
                    "replacement_image"
                ),
            }

        data.pop("retry", None)
        data.pop("fallback", None)

        return data
