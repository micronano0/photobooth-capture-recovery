"""Read-only snapshot of an active Photobooth collage job."""

from typing import Any


def build_preview_state(
    job: Any,
    state: str,
) -> dict:

    if job is None or job._media_type != "collage":
        return {"active": False}

    if state not in {"counting", "capture", "approval"}:
        return {"active": False}

    processing = job._configuration_set.processing
    capture_sets = tuple(job._capture_sets)

    slots = []
    capture_index = 0

    for index, definition in enumerate(
        processing.merge_definition
    ):
        slot = definition.model_dump(mode="json")
        slot["index"] = index
        slot["capture_index"] = None
        slot["capture_id"] = None

        if definition.predefined_image:
            slot["status"] = "predefined"

        else:
            slot["capture_index"] = capture_index

            if capture_index < len(capture_sets):
                capture = capture_sets[capture_index].captures[0]
                slot["capture_id"] = str(capture.uuid)
                slot["status"] = "captured"

            elif (
                capture_index == len(capture_sets)
                and state in {"counting", "capture"}
            ):
                slot["status"] = "live"

            else:
                slot["status"] = "pending"

            capture_index += 1

        slots.append(slot)

    return {
        "active": True,
        "job_id": str(job._job_identifier),
        "state": state,
        "captures_taken": len(capture_sets),
        "total_captures": capture_index,
        "processing": processing.model_dump(mode="json"),
        "slots": slots,
    }
