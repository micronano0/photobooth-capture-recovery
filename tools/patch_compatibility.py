"""Integration with other Photobooth plugins."""

import ast
import subprocess
import tempfile

from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]

BEGIN = "    # BEGIN PHOTOBOOTH CAPTURE RECOVERY"
END = "    # END PHOTOBOOTH CAPTURE RECOVERY"

APP_ANCHOR = "    # serve the spa # this is last"


def patch_application(local):
    """Insert only the Capture Recovery application block."""

    reference = (ROOT / "patched/application.py").read_text()

    lines = reference.splitlines(keepends=True)

    starts = [
        i for i, line in enumerate(lines)
        if line.startswith(BEGIN)
    ]

    ends = [
        i for i, line in enumerate(lines)
        if line.startswith(END)
    ]

    if len(starts) != 1 or len(ends) != 1:
        raise RuntimeError("Application patch markers not unique")

    if starts[0] >= ends[0]:
        raise RuntimeError("Invalid application patch markers")

    block = "".join(lines[starts[0]:ends[0] + 1])

    if block in local:
        return local

    if BEGIN in local or END in local:
        raise RuntimeError("Existing application patch differs")

    if local.count(APP_ANCHOR) != 1:
        raise RuntimeError("Application anchor not unique")

    result = local.replace(
        APP_ANCHOR,
        block + "\n" + APP_ANCHOR,
        1,
    )

    ast.parse(result)

    return result


def patch_livecollagepreview(local):
    """Preserve local Live Collage Preview modifications."""

    folder = ROOT / "compatibility/livecollagepreview"

    original = (folder / "preview_state-original.py").read_text()
    patched = (folder / "preview_state.py").read_text()

    if local == original or local == patched:
        ast.parse(patched)
        return patched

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
            ["git", "merge-file", "-p", *map(str, paths)],
            capture_output=True,
            text=True,
        )

        if result.returncode != 0:
            raise RuntimeError(
                "Unsupported Live Collage Preview modifications"
            )

        ast.parse(result.stdout)

        return result.stdout


def unpatch_application(local):
    """Remove only our application integration."""

    lines = local.splitlines(keepends=True)

    starts = [
        i for i, line in enumerate(lines)
        if line.startswith(BEGIN)
    ]

    ends = [
        i for i, line in enumerate(lines)
        if line.startswith(END)
    ]

    if not starts and not ends:
        return local

    if len(starts) != 1 or len(ends) != 1:
        raise RuntimeError("Application markers not unique")

    start, end = starts[0], ends[0]

    if start >= end:
        raise RuntimeError("Invalid application markers")

    end += 1

    if end < len(lines) and not lines[end].strip():
        end += 1

    result = "".join(lines[:start] + lines[end:])

    ast.parse(result)

    return result
