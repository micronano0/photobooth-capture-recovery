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

    if getattr(job, "recovery_slots", None) is not None:
        return build_recovery_preview_state(job, state)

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


def build_recovery_preview_state(job, state):
    processing = job._configuration_set.processing
    capture_sets = tuple(job._capture_sets)

    recovery = job.recovery_slots
    current = recovery.current

    captures = {
        str(capture.filepath): (index, capture)
        for index, capture_set in enumerate(capture_sets)
        for capture in capture_set.captures
    }

    slots = []

    for item in recovery.slots:
        slot = item.definition.model_dump(mode="json")

        slot["index"] = item.index
        slot["capture_index"] = None
        slot["capture_id"] = None

        status = item.state.value

        if status == "captured":
            match = captures.get(str(item.filepath))

            if match is not None:
                index, capture = match
                slot["capture_index"] = index
                slot["capture_id"] = str(capture.uuid)

            slot["status"] = "captured"

        elif status == "previous":
            match = captures.get(str(item.filepath))

            if match is not None:
                index, capture = match
                slot["capture_index"] = index
                slot["capture_id"] = str(capture.uuid)
                slot["status"] = "captured"
            else:
                slot["status"] = "empty"

        elif status in {"predefined", "replacement"}:
            slot["status"] = "predefined"
            slot["predefined_image"] = str(item.filepath)

        elif status == "empty":
            slot["status"] = "empty"

        elif (
            current is item
            and state in {"counting", "capture"}
        ):
            slot["status"] = "live"

        else:
            slot["status"] = "pending"

        slots.append(slot)

    return {
        "active": True,
        "job_id": str(job._job_identifier),
        "state": state,
        "captures_taken": recovery.completed,
        "total_captures": recovery.total,
        "processing": processing.model_dump(mode="json"),
        "slots": slots,
    }
