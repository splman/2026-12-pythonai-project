"""Check Python formatting with Ruff."""

import subprocess
import sys
from pathlib import Path

ROOT_DIRECTORY = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT_DIRECTORY))

# pylint: disable=wrong-import-position
from bin._environment import require_virtual_environment  # noqa: E402


def main() -> int:
    """Check formatting of project Python code without modifying files.

    Example:
        >>> callable(main)
        True
    """
    return subprocess.run(
        [
            sys.executable,
            "-m",
            "ruff",
            "format",
            "--check",
            "src",
            "bin",
            "tests",
            "features",
            "main.py",
        ],
        cwd=ROOT_DIRECTORY,
        check=False,
    ).returncode


if __name__ == "__main__":
    require_virtual_environment()
    raise SystemExit(main())
