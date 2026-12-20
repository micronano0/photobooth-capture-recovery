from dataclasses import dataclass
from enum import Enum
from pathlib import Path


class SlotState(str, Enum):
    PENDING = "pending"
    CAPTURED = "captured"
    PREDEFINED = "predefined"
    REPLACEMENT = "replacement"
    PREVIOUS = "previous"
    EMPTY = "empty"


@dataclass
class CollageSlot:
    index: int
    definition: object
    state: SlotState = SlotState.PENDING
    filepath: Path | None = None


class CollageSlots:

    def __init__(self, merge_definition):
        self.slots = []

        for index, definition in enumerate(merge_definition):
            definition = definition.model_copy(deep=True)

            predefined = definition.predefined_image

            self.slots.append(
                CollageSlot(
                    index=index,
                    definition=definition,
                    state=(
                        SlotState.PREDEFINED
                        if predefined
                        else SlotState.PENDING
                    ),
                    filepath=(
                        Path(predefined)
                        if predefined
                        else None
                    ),
                )
            )

    @property
    def total(self):
        return sum(
            slot.state != SlotState.PREDEFINED
            for slot in self.slots
        )

    @property
    def remaining(self):
        return sum(
            slot.state == SlotState.PENDING
            for slot in self.slots
        )

    @property
    def completed(self):
        return self.total - self.remaining

    @property
    def captured(self):
        return sum(
            slot.state == SlotState.CAPTURED
            for slot in self.slots
        )

    @property
    def finished(self):
        return self.remaining == 0

    @property
    def current(self):
        return next(
            (
                slot for slot in self.slots
                if slot.state == SlotState.PENDING
            ),
            None,
        )

    @property
    def previous_photo(self):
        for slot in reversed(self.slots):
            if slot.state == SlotState.CAPTURED:
                return slot.filepath

        return None

    def complete(self, state, filepath=None):
        state = SlotState(state)

        if state not in (
            SlotState.CAPTURED,
            SlotState.REPLACEMENT,
            SlotState.PREVIOUS,
            SlotState.EMPTY,
        ):
            raise ValueError("Invalid completion state")

        slot = self.current

        if slot is None:
            raise RuntimeError("No pending collage slot")

        if state != SlotState.EMPTY:
            if filepath is None:
                raise ValueError("Image path required")

            filepath = Path(filepath)

            if not filepath.is_file():
                raise FileNotFoundError(filepath)

        slot.state = state
        slot.filepath = (
            None if state == SlotState.EMPTY else filepath
        )

        return slot

    def reject_capture(self, index):
        slot = self.slots[index]

        if slot.state != SlotState.CAPTURED:
            raise ValueError("Slot is not a captured photo")

        if any(
            item.state != SlotState.PENDING
            and item.state != SlotState.PREDEFINED
            for item in self.slots[index + 1:]
        ):
            raise RuntimeError(
                "Cannot reject an earlier completed slot"
            )

        filepath = slot.filepath
        slot.state = SlotState.PENDING
        slot.filepath = None

        return filepath

    def snapshot(self):
        return [
            {
                "index": slot.index,
                "state": slot.state.value,
                "filepath": (
                    str(slot.filepath)
                    if slot.filepath
                    else None
                ),
            }
            for slot in self.slots
        ]

    def build_merge_definition(self):
        if not self.finished:
            raise RuntimeError(
                "Collage still contains pending slots"
            )

        definitions = []

        for slot in self.slots:
            if slot.state == SlotState.EMPTY:
                continue

            definition = slot.definition.model_copy(
                deep=True
            )

            if slot.state in (
                SlotState.REPLACEMENT,
                SlotState.PREVIOUS,
            ):
                if not slot.filepath or not slot.filepath.is_file():
                    raise FileNotFoundError(slot.filepath)

                definition.predefined_image = slot.filepath

            definitions.append(definition)

        return definitions

    def captured_files(self):
        return [
            slot.filepath
            for slot in self.slots
            if slot.state == SlotState.CAPTURED
        ]

    def relocate_capture(self, old_path, new_path):
        old_path = Path(old_path)
        new_path = Path(new_path)

        if not new_path.is_file():
            raise FileNotFoundError(new_path)

        affected = [
            slot for slot in self.slots
            if slot.state in (
                SlotState.CAPTURED,
                SlotState.PREVIOUS,
            )
            and slot.filepath == old_path
        ]

        if not affected:
            raise ValueError("Capture path not registered")

        for slot in affected:
            slot.filepath = new_path

        return len(affected)
