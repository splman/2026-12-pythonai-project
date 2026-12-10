"""Check production-code docstrings with pydocstyle."""

import subprocess
import sys
from pathlib import Path


ROOT_DIRECTORY = Path(__file__).resolve().parent.parent


def main() -> int:
    """Run pydocstyle over production Python modules.

    Example:
        >>> callable(main)
        True
    """
    return subprocess.run(
        [
            sys.executable,
            "-m",
            "pydocstyle",
            "--convention=pep257",
            "src",
            "bin",
            "main.py",
        ],
        cwd=ROOT_DIRECTORY,
        check=False,
    ).returncode


if __name__ == "__main__":
    raise SystemExit(main())
