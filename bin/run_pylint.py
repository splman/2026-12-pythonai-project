"""Run Pylint on the project's Python code."""

import subprocess
import sys
from pathlib import Path


ROOT_DIRECTORY = Path(__file__).resolve().parent.parent


def main() -> int:
    """Run Pylint from the project root and return its exit status.

    Example:
        >>> callable(main)
        True
    """
    result = subprocess.run(
        [
            sys.executable,
            "-m",
            "pylint",
            "src",
            "bin",
            "tests",
            str(Path("features") / "steps"),
        ],
        cwd=ROOT_DIRECTORY,
        check=False,
    )
    return result.returncode


if __name__ == "__main__":
    raise SystemExit(main())
