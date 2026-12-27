"""Installer for Photobooth Capture Recovery."""

import argparse
import ast
import hashlib
import importlib.metadata
import json
import os
import shutil
import subprocess
import sys
import sysconfig
import tempfile
import time
import urllib.request

from datetime import datetime
from pathlib import Path

from patch_backend import BACKENDS, patch_backend
from patch_frontend import ASSETS, NEW_ASSETS, patch_frontend
from patch_compatibility import (
    patch_application,
    unpatch_application,
    patch_livecollagepreview,
)


ROOT = Path(__file__).resolve().parents[1]
NAME = "photoboothcapturerecovery"
SERVICE = "photobooth-app.service"
KIOSK_SERVICE = "photobooth-kiosk.service"

VERSION = "9.0.0"

SITE = Path(sysconfig.get_paths()["purelib"])
APP = SITE / "photobooth/application.py"
WEB = SITE / "web/frontend/assets"


def run(*args):
    return subprocess.check_output(
        args, text=True
    ).strip()


def kiosk_is_active():
    if SERVICE != "photobooth-app.service":
        return False

    return subprocess.run(
        ["systemctl", "--user", "is-active", "--quiet", KIOSK_SERVICE],
        check=False,
    ).returncode == 0


def restore_kiosk(was_active):
    if not was_active:
        return

    subprocess.run(
        ["systemctl", "--user", "start", KIOSK_SERVICE],
        check=True,
    )

    print("OK - Photobooth kiosk restored")


def restart():
    subprocess.run(
        ["systemctl", "--user", "restart", SERVICE],
        check=True,
    )

    deadline = time.monotonic() + 60

    while time.monotonic() < deadline:
        try:
            with urllib.request.urlopen(
                "http://127.0.0.1:8000/",
                timeout=2,
            ) as response:
                if response.status == 200:
                    return
        except OSError:
            pass

        time.sleep(1)

    raise RuntimeError("Photobooth web interface unavailable")


def checksum(content):
    return hashlib.sha256(content).hexdigest()


def read_optional(path):
    return path.read_bytes() if path.is_file() else None


def write_file(path, content):
    if content is None:
        path.unlink(missing_ok=True)
        return

    path.parent.mkdir(parents=True, exist_ok=True)

    fd, temporary = tempfile.mkstemp(
        prefix=".capture-recovery-",
        dir=path.parent,
    )

    try:
        with os.fdopen(fd, "wb") as stream:
            stream.write(content)

        mode = path.stat().st_mode & 0o777 if path.exists() else 0o644
        os.chmod(temporary, mode)
        os.replace(temporary, path)

    finally:
        Path(temporary).unlink(missing_ok=True)


def environment():
    if importlib.metadata.version("photobooth-app") != VERSION:
        raise RuntimeError(
            f"Only Photobooth {VERSION} is supported"
        )

    if not shutil.which("git"):
        raise RuntimeError("git is required")

    data = Path(run(
        "systemctl", "--user", "show", SERVICE,
        "--property=WorkingDirectory", "--value",
    ))

    if not data.is_absolute() or not data.is_dir():
        raise RuntimeError("Photobooth data directory not found")

    if not APP.is_file() or not WEB.is_dir():
        raise RuntimeError("Photobooth installation not found")

    return data


def upgrade_config(config):
    """Convert legacy configuration to the current structure."""

    config = dict(config)

    config.setdefault("common", {"plugin_enabled": False})

    config.setdefault("single_image", {
        "enabled": False,
        "max_retries": 2,
        "retry_delay": 2.0,
        "show_notification": True,
        "fallback_mode": "manual",
    })

    collage = dict(config.get("collage") or {})

    retry = config.pop("retry", {})
    fallback = config.pop("fallback", {})

    collage.setdefault("enabled", True)
    collage.setdefault("max_retries", 2)
    collage.setdefault("retry_delay", 2.0)
    collage.setdefault("show_notification", True)
    collage.setdefault("fallback_mode", "manual")
    collage.setdefault("replacement_image", None)

    for key in ("max_retries", "retry_delay", "show_notification"):
        if key in retry:
            collage[key] = retry[key]

    if "mode" in fallback:
        collage["fallback_mode"] = fallback["mode"]

    if "replacement_image" in fallback:
        collage["replacement_image"] = fallback["replacement_image"]

    config["collage"] = collage

    config.setdefault("notifications", {
        "retry": None,
        "previous": None,
        "replacement": None,
        "empty": None,
        "recovery": None,
        "manual": None,
        "abort": None,
    })

    return config


def downgrade_config(config):
    """Provide legacy fields while retaining current settings."""

    config = upgrade_config(config)
    collage = config["collage"]

    config["retry"] = {
        "max_retries": collage["max_retries"],
        "retry_delay": collage["retry_delay"],
        "show_notification": collage["show_notification"],
    }

    config["fallback"] = {
        "mode": collage["fallback_mode"],
        "replacement_image": collage["replacement_image"],
    }

    return config


def prepare(data):
    changes = {}

    for name in BACKENDS:
        category = (
            "backends"
            if name in ("abstractbackend", "gphoto2", "picamera2")
            else ""
        )

        if name == "acquisition_router":
            path = SITE / "photobooth/routers/api/acquisition.py"
        else:
            path = SITE / "photobooth/services" / category / f"{name}.py"

        result = patch_backend(name, path.read_text())
        ast.parse(result)
        changes[path] = result.encode()

    changes[APP] = patch_application(APP.read_text()).encode()

    for name in ASSETS:
        path = WEB / name

        changes[path] = patch_frontend(
            name, path.read_text()
        ).encode()

    for name in NEW_ASSETS:
        path = WEB / name

        if path.exists():
            raise RuntimeError(f"Asset already exists: {path}")

        changes[path] = (
            ROOT / "patched/frontend" / name
        ).read_bytes()

    plugin = data / "plugins" / NAME

    if plugin.exists():
        raise RuntimeError(
            "Capture Recovery already exists. "
            "Remove the previous installation first."
        )

    for source in (ROOT / NAME).rglob("*.py"):
        relative = source.relative_to(ROOT / NAME)
        content = source.read_bytes()

        ast.parse(content)
        changes[plugin / relative] = content

    preview = (
        data / "plugins/photoboothlivecollagepreview/preview_state.py"
    )

    if preview.is_file():
        changes[preview] = patch_livecollagepreview(
            preview.read_text()
        ).encode()

        print("OK - Live Collage Preview detected")

    config = data / "config" / f"{NAME}.json"

    current_config = (
        json.loads(config.read_text())
        if config.exists()
        else {}
    )

    changes[config] = json.dumps(
        upgrade_config(current_config),
        indent=2,
        ensure_ascii=False,
    ).encode()

    return changes


def transaction(changes, remove_plugin=None):
    kiosk_was_active = kiosk_is_active()
    previous = {
        path: read_optional(path)
        for path in changes
    }

    removed = None

    try:
        for path, content in changes.items():
            write_file(path, content)

        if remove_plugin and remove_plugin.exists():
            removed = remove_plugin.with_name(
                "." + remove_plugin.name + "-removing"
            )

            if removed.exists():
                raise RuntimeError(
                    f"Temporary plugin directory exists: {removed}"
                )

            remove_plugin.rename(removed)

        restart()
        restore_kiosk(kiosk_was_active)

    except BaseException:
        print("ERROR - Restoring previous files")

        if removed and removed.exists():
            removed.rename(remove_plugin)

        for path, content in previous.items():
            write_file(path, content)

        restart()
        restore_kiosk(kiosk_was_active)
        raise

    if removed and removed.exists():
        shutil.rmtree(removed)


def install(data, dry_run=False):
    base = data / "plugin-backups" / NAME
    manifest = base / "manifest.json"

    if manifest.exists():
        raise RuntimeError("Installation manifest already exists")

    changes = prepare(data)

    print(f"OK - {len(changes)} files prepared")

    if dry_run:
        for path in changes:
            print(path)

        print("OK - Dry run completed. No files changed.")
        return

    backup = base / datetime.now().strftime("%Y%m%d-%H%M%S")
    backup.mkdir(parents=True)

    records = []

    for index, (path, content) in enumerate(changes.items()):
        original = read_optional(path)

        saved = None

        if original is not None:
            saved = str(backup / f"{index:03d}.backup")
            Path(saved).write_bytes(original)

        records.append({
            "path": str(path),
            "backup": saved,
            "original_hash": (
                checksum(original)
                if original is not None else None
            ),
            "installed_hash": checksum(content),
        })

    write_file(
        manifest,
        json.dumps(records, indent=2).encode(),
    )

    try:
        transaction(changes)
    except BaseException:
        restored = all(
            (
                checksum(Path(record["path"]).read_bytes())
                if Path(record["path"]).is_file()
                else None
            ) == record["original_hash"]
            for record in records
        )

        if restored:
            manifest.unlink(missing_ok=True)

            plugin = data / "plugins" / NAME

            if plugin.exists():
                shutil.rmtree(plugin)

            print("OK - Original files restored")
        else:
            print(f"Manifest retained: {manifest}")

        print(f"Backup retained: {backup}")
        raise

    print("OK - Capture Recovery installed")
    print(f"Backup: {backup}")


def uninstall(data, dry_run=False):
    manifest = (
        data / "plugin-backups" / NAME / "manifest.json"
    )

    if not manifest.is_file():
        raise RuntimeError("Installation manifest not found")

    records = json.loads(manifest.read_text())
    changes = {}

    config = data / "config" / f"{NAME}.json"

    for record in records:
        path = Path(record["path"])

        if path == config:
            continue

        current = read_optional(path)

        if path == APP:
            if current is None:
                raise RuntimeError("Application file missing")

            changes[path] = unpatch_application(
                current.decode()
            ).encode()

            continue

        if (
            current is None
            or checksum(current) != record["installed_hash"]
        ):
            raise RuntimeError(
                f"File changed after installation: {path}"
            )

        saved = record["backup"]

        original = Path(saved).read_bytes() if saved else None

        if original is not None:
            if checksum(original) != record["original_hash"]:
                raise RuntimeError(f"Backup checksum mismatch: {path}")

        changes[path] = original

    if config.is_file():
        changes[config] = json.dumps(
            downgrade_config(json.loads(config.read_text())),
            indent=2,
            ensure_ascii=False,
        ).encode()

    if dry_run:
        print(f"OK - {len(changes)} files ready for removal")
        return

    transaction(
        changes,
        remove_plugin=data / "plugins" / NAME,
    )

    manifest.unlink()

    print("OK - Capture Recovery uninstalled")
    print("Configuration and backups retained")


def main():
    parser = argparse.ArgumentParser()

    parser.add_argument(
        "action",
        choices=("install", "uninstall"),
    )

    parser.add_argument(
        "--dry-run",
        action="store_true",
    )

    args = parser.parse_args()
    data = environment()

    print(f"Photobooth: {VERSION}")
    print(f"Site: {SITE}")
    print(f"Data: {data}")

    if args.action == "install":
        install(data, args.dry_run)
    else:
        uninstall(data, args.dry_run)


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        sys.exit(1)
