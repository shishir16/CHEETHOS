#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$ROOT"

if [[ -x "$ROOT/.venv/bin/python" ]]; then
  exec "$ROOT/.venv/bin/python" -m cheethos "$@"
fi

if [[ -x "$ROOT/venv/bin/python" ]]; then
  exec "$ROOT/venv/bin/python" -m cheethos "$@"
fi

if command -v python3 >/dev/null 2>&1; then
  exec python3 -m cheethos "$@"
fi

if command -v python >/dev/null 2>&1; then
  exec python -m cheethos "$@"
fi

echo "Python not found. Install Python 3.10+ and follow README.md install steps." >&2
exit 1
