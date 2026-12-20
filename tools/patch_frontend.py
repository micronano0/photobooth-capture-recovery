"""Frontend compatibility for Photobooth Capture Recovery."""

import hashlib
import subprocess
import tempfile

from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]

ASSETS = (
    "AdminConfigPage-C6cZa9kQ.js",
    "i18n-DZ1vrKj4.js",
    "index-o8tcM5MT.js",
)

NEW_ASSETS = (
    "capture-recovery-i18n.js",
    "capture-recovery-manual.js",
)


def digest(content):
    return hashlib.sha256(content.encode("utf-8")).hexdigest()


def patch_frontend(name, local):
    if name not in ASSETS:
        raise ValueError(f"Unknown frontend asset: {name}")

    original = (
        ROOT / "upstream/frontend" / name
    ).read_text()

    patched = (
        ROOT / "patched/frontend" / name
    ).read_text()

    if local == original:
        return patched

    variants = ROOT / "compatibility/frontend"

    variant = variants / f"{digest(local)}-{name}"

    if variant.is_file():
        return variant.read_text()

    with tempfile.TemporaryDirectory() as directory:
        folder = Path(directory)

        paths = [
            folder / "local.js",
            folder / "original.js",
            folder / "patched.js",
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
                f"{name}: unsupported local modifications"
            )

        return result.stdout
