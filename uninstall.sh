#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "$0")" && pwd)"
VENV="$(pipx environment --value PIPX_LOCAL_VENVS)/photobooth-app"

exec "$VENV/bin/python" "$ROOT/tools/setup_plugin.py" uninstall "$@"
