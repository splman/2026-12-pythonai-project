"""Measure unit-test coverage for the application package."""

import subprocess
import sys
from pathlib import Path


ROOT_DIRECTORY = Path(__file__).resolve().parent.parent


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
    raise SystemExit(main())
