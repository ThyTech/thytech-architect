#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

if [ "${1:-}" = "--project" ] && [ -n "${2:-}" ]; then
  python3 "$SCRIPT_DIR/install.py" --project "$2"
elif [ "${1:-}" = "--uninstall-global" ]; then
  python3 "$SCRIPT_DIR/install.py" --uninstall-global
else
  python3 "$SCRIPT_DIR/install.py" --global
fi
