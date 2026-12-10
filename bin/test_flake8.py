"""Check project Python code with Flake8."""

import subprocess
import sys
from pathlib import Path


ROOT_DIRECTORY = Path(__file__).resolve().parent.parent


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
    raise SystemExit(main())
