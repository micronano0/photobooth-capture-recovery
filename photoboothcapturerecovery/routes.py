"""API for manual capture recovery."""

from typing import Literal

from fastapi import APIRouter, HTTPException, Response
from pydantic import BaseModel

from .manual import manual_recovery


router = APIRouter(
    prefix="/api/capturerecovery",
    tags=["Capture Recovery"],
)


class ManualDecision(BaseModel):
    request_id: str
    decision: Literal["retry", "skip", "abort"]


@router.get("/manual/status")
def manual_status(response: Response):
    response.headers["Cache-Control"] = "no-store"

    result = manual_recovery.status()

    if result["active"]:
        from .photoboothcapturerecovery import get_recovery_config

        config = get_recovery_config()

        result["message"] = (
            config.notifications.manual
            if config is not None
            else None
        )

    return result


@router.post("/manual/decision")
def manual_decision(
    command: ManualDecision,
    response: Response,
):
    response.headers["Cache-Control"] = "no-store"

    accepted = manual_recovery.submit(
        command.request_id,
        command.decision,
    )

    if not accepted:
        raise HTTPException(
            status_code=409,
            detail="Manual recovery request no longer active",
        )

    return {"accepted": True}
