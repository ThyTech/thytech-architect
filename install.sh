#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

if [ "$#" -gt 0 ]; then
  python3 "$SCRIPT_DIR/install.py" "$@"
else
  python3 "$SCRIPT_DIR/install.py" --global
fi
