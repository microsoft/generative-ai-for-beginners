#!/usr/bin/env bash
set -Eeuo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT_DIR"

if command -v python3 >/dev/null 2>&1; then
  PYTHON="python3"
elif command -v python >/dev/null 2>&1; then
  PYTHON="python"
else
  echo "Python 3.10 or newer is required. Install Python and try again." >&2
  exit 1
fi

"$PYTHON" - <<'PY'
import sys
if sys.version_info < (3, 10):
    raise SystemExit(f"Python 3.10+ is required; found {sys.version.split()[0]}.")
print(f"Using Python {sys.version.split()[0]}")
PY

if [[ ! -x ".venv/bin/python" ]]; then
  "$PYTHON" -m venv .venv
fi

VENV_PYTHON="$ROOT_DIR/.venv/bin/python"
"$VENV_PYTHON" -m pip install --upgrade pip
"$VENV_PYTHON" -m pip install -r requirements.txt
"$VENV_PYTHON" -m pip check

if [[ ! -f .env ]]; then
  cp .env.copy .env
  echo "Created .env from .env.copy. Add credentials for your chosen provider before running API examples."
else
  echo "Keeping existing .env file."
fi

echo
echo "Setup complete. Activate the environment with:"
echo "  source .venv/bin/activate"
echo "Then open 00-course-setup/README.md and configure the provider needed for your lesson."
