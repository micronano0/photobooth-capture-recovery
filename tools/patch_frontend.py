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



ADMIN_ASSET = "AdminConfigPage-C6cZa9kQ.js"

ADMIN_ORIGINAL_HASH = (
    "6fdc9fcc03c336a89c1f2b3c9f2b5ca640"
    "528492a3da643fd82d8d4598649d49"
)

ADMIN_FALLBACK = 'e.replace(/_/g,` `).split(`.`).pop()'

ADMIN_PREFIXES = (
    'e===`overlayanalyzer.overlayanalyzer`?`OverlayAnalyzer`:',
    'e===`photoboothdesigner.photoboothdesigner`?`Designer`:',
    'e===`photoboothlivecollagepreview.photoboothlivecollagepreview`?`Live Collage`:',
)

RECOVERY_PREFIX = (
    'e===`photoboothcapturerecovery.photoboothcapturerecovery`'
    '?`Capture Recovery`:'
)


def patch_admin_modular(local):
    """Preserve independent plugin integrations."""

    import re

    pattern = (
        r"label:((?:"
        + "|".join(re.escape(p) for p in ADMIN_PREFIXES)
        + r")*)"
        + re.escape(ADMIN_FALLBACK)
        + r",replace:"
    )

    matches = list(re.finditer(pattern, local))

    if len(matches) != 1:
        return None

    match = matches[0]
    prefixes = match.group(1)

    for prefix in ADMIN_PREFIXES:
        if prefixes.count(prefix) > 1:
            return None

    normalized = (
        local[:match.start(1)]
        + local[match.end(1):]
    )

    export = "export{Vh as default};"

    markers = (
        "/* Overlay Analyzer Integration */",
        "/* BEGIN PHOTOBOOTH DESIGNER */",
    )

    positions = [
        normalized.index(marker)
        for marker in markers
        if marker in normalized
    ]

    suffix = ""

    if positions:
        position = min(positions)
        before = normalized[:position]
        stripped = before.rstrip()

        if stripped.endswith(export):
            core = stripped
            suffix = normalized[len(stripped):]
        else:
            core = stripped + export
            suffix = normalized[len(stripped):]

            if suffix.count(export) != 1:
                return None

            suffix = suffix.replace(export, "", 1)

    else:
        core = normalized

    if digest(core) != ADMIN_ORIGINAL_HASH:
        return None

    variant = (
        ROOT / "compatibility/frontend"
        / f"{ADMIN_ORIGINAL_HASH}-{ADMIN_ASSET}"
    )

    patched = variant.read_text()

    label = "label:" + ADMIN_FALLBACK

    if patched.count(label) != 1:
        raise RuntimeError("Admin menu anchor not unique")

    patched = patched.replace(
        label,
        "label:" + prefixes + RECOVERY_PREFIX + ADMIN_FALLBACK,
        1,
    )

    if suffix:
        patched += suffix

    return patched


def patch_frontend(name, local):
    if name not in ASSETS:
        raise ValueError(f"Unknown frontend asset: {name}")

    if name == ADMIN_ASSET:
        result = patch_admin_modular(local)

        if result is not None:
            return result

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
