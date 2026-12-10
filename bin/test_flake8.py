"""Check project Python code with Flake8."""

import subprocess
import sys
from pathlib import Path

ROOT_DIRECTORY = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT_DIRECTORY))

# pylint: disable=wrong-import-position
from bin._environment import require_virtual_environment  # noqa: E402


def main() -> int:
    """Run Flake8 over application code, tests, and Behave steps.

    Example:
        >>> callable(main)
        True
    """
    return subprocess.run(
        [
            sys.executable,
            "-m",
            "flake8",
            "src",
            "bin",
            "tests",
            "features/steps",
            "main.py",
        ],
        cwd=ROOT_DIRECTORY,
        check=False,
    ).returncode


if __name__ == "__main__":
    require_virtual_environment()
    raise SystemExit(main())
