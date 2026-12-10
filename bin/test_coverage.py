"""Measure unit-test coverage for the application package."""

import subprocess
import sys
from pathlib import Path

ROOT_DIRECTORY = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT_DIRECTORY))

# pylint: disable=wrong-import-position
from bin._environment import require_virtual_environment  # noqa: E402


def main() -> int:
    """Run unit tests under Coverage.py and print the source report.

    Example:
        >>> callable(main)
        True
    """
    commands = [
        [
            sys.executable,
            "-m",
            "coverage",
            "run",
            "--source=src",
            "-m",
            "unittest",
            "discover",
            "-s",
            "tests",
        ],
        [sys.executable, "-m", "coverage", "report", "--show-missing"],
    ]
    for command in commands:
        result = subprocess.run(command, cwd=ROOT_DIRECTORY, check=False)
        if result.returncode:
            return result.returncode
    return 0


if __name__ == "__main__":
    require_virtual_environment()
    raise SystemExit(main())
