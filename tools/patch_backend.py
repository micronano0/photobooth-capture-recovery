"""Portable backend patches for Photobooth Capture Recovery."""

import ast
import hashlib
import subprocess
import tempfile

from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]

BACKENDS = (
    "abstractbackend",
    "gphoto2",
    "picamera2",
    "acquisition",
    "processing",
    "acquisition_router",
)


def replace_once(text, old, new):
    if text.count(old) != 1:
        raise RuntimeError(
            f"Patch anchor not unique: {old[:100]!r}"
        )
    return text.replace(old, new, 1)


def merge_source(name, local, original, patched):
    """Merge local modifications without silently resolving conflicts."""

    with tempfile.TemporaryDirectory() as directory:
        folder = Path(directory)

        paths = [
            folder / "local.py",
            folder / "original.py",
            folder / "patched.py",
        ]

        for path, content in zip(
            paths, (local, original, patched)
        ):
            path.write_text(content)

        result = subprocess.run(
            [
                "git", "merge-file", "-p",
                "-L", "LOCAL",
                "-L", "ORIGINAL",
                "-L", "CAPTURE-RECOVERY",
                *map(str, paths),
            ],
            capture_output=True,
            text=True,
        )

        if result.returncode != 0:
            raise RuntimeError(
                f"{name}: automatic merge failed "
                f"(exit {result.returncode})"
            )

        ast.parse(result.stdout)

        return result.stdout



def prepare_gphoto2(local, original, patched):
    """Preserve supported local Canon capture modifications."""

    delay = (
        "time.sleep(0.5)  "
        "# Canon EOS 1000D: wait after mode switch"
    )

    old_error = (
        '                            logger.critical(f"error capture! '
        'check logs for errors. {exc}")\n'
        '\n'
        '                            # try again in next loop\n'
        '                            time.sleep(0.6)  # if it fails before '
        'next round, wait little because it might fail fast again\n'
        '                            continue\n'
    )

    new_error = (
        '                            logger.warning(\n'
        '                                f"trigger_capture failed: {exc}. "\n'
        '                                "Checking camera events for an '
        'already captured image."\n'
        '                            )\n'
        '                            # Do not trigger another capture.\n'
        '                            # Continue to the event loop to recover '
        'an existing JPEG.\n'
    )

    standby = (
        '\n'
        '                    # Canon EOS: nach erfolgreicher Aufnahme '
        'wieder Standby anfordern.\n'
        '                    # Verhindert unnoetige LiveView-/'
        'Preview-Anforderungen.\n'
        '                    self._mode_machine.request_standby()\n'
    )

    if delay in original and delay not in local:
        original = replace_once(
            original, "                            " + delay + "\n", ""
        )
        patched = replace_once(
            patched, "                                " + delay + "\n", ""
        )

    if old_error in local:
        local = replace_once(local, old_error, new_error)

    if standby in local:
        local = replace_once(local, standby, "")

        anchor = "                            req.condition.notify_all()\n"

        patched = replace_once(
            patched,
            anchor,
            anchor + "\n"
            "                        self._mode_machine.request_standby()\n"
        )

    return local, original, patched



def prepare_picamera2(local, original, patched):
    """Preserve supported local EXIF metadata generation."""

    capture = (
        "_ = self._picamera2.capture_file"
        "(filepath, wait=1.5)  # type: ignore"
    )

    capture_exif = (
        "capture_metadata = self._picamera2.capture_file"
        "(filepath, wait=1.5)  # type: ignore"
    )

    exif_writer = "write_capture_exif(filepath, capture_metadata)"

    local_block = (
        "                        " + capture_exif + "\n"
        "                        " + exif_writer + "\n"
    )

    if local_block in local:
        local = replace_once(
            local,
            local_block,
            "                        " + capture + "\n"
        )

        patched = replace_once(
            patched,
            "                            " + capture + "\n",
            "                            " + capture_exif + "\n"
            "                            " + exif_writer + "\n"
        )

    return local, original, patched


def patch_backend(name, local):
    """Prepare a patched backend without modifying installed files."""

    if name not in BACKENDS:
        raise ValueError(f"Unknown backend: {name}")

    original = (
        ROOT / "upstream" / f"{name}-original.py"
    ).read_text()

    patched = (
        ROOT / "patched" / f"{name}.py"
    ).read_text()

    ast.parse(local)

    digest = hashlib.sha256(local.encode()).hexdigest()

    variant = (
        ROOT / "compatibility" / "backend"
        / f"{digest}-{name}.py"
    )

    if variant.is_file():
        result = variant.read_text()
        ast.parse(result)
        return result


    if local == original:
        ast.parse(patched)
        return patched

    if name == "gphoto2":
        local, original, patched = prepare_gphoto2(
            local, original, patched
        )

    if name == "picamera2":
        local, original, patched = prepare_picamera2(
            local, original, patched
        )

    return merge_source(name, local, original, patched)
