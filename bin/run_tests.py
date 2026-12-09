"""Run all configured test suites for the Dragon project."""

import subprocess
import sys
from pathlib import Path


ROOT_DIRECTORY = Path(__file__).resolve().parent.parent


def run_command(arguments: list[str]) -> None:
    """Run a command and stop when it fails.

    :param arguments: Command and arguments to execute.
    :return: None.
    :raises subprocess.CalledProcessError: If the command returns a failure.

    Example:
        >>> callable(run_command)
        True
    """
    subprocess.run(
        arguments,
        cwd=ROOT_DIRECTORY,
        check=True,
    )


def main() -> int:
    """Run unittest, doctest, Behave, and property tests.

    :return: Process exit code.

    Example:
        >>> callable(main)
        True
    """
    commands = [
        [sys.executable, "-m", "unittest", "discover", "-s", "tests", "-v"],
        [
            sys.executable, "-m", "doctest", "src/dragon.py",
            "src/position.py", "src/__init__.py",
        ],
        [sys.executable, "-m", "behave"],
    ]

    try:
        for command in commands:
            run_command(command)
    except subprocess.CalledProcessError as error:
        return error.returncode

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
