#!/usr/bin/env bash
set -eu
SCRIPT_DIRECTORY="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_DIRECTORY="$(cd -- "$SCRIPT_DIRECTORY/.." && pwd)"
PYTHON="$PROJECT_DIRECTORY/.venv/bin/python"
if [ -x "$PYTHON" ]; then
    exec "$PYTHON" "$SCRIPT_DIRECTORY/run_pylint.py" "$@"
fi
printf '%s\n' 'A project virtual environment is required. Create .venv first.' >&2
exit 1
