"""Run Pylint on the project's Python code."""

import subprocess
import sys
from pathlib import Path

ROOT_DIRECTORY = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT_DIRECTORY))

# pylint: disable=wrong-import-position
from bin._environment import require_virtual_environment  # noqa: E402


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
    require_virtual_environment()
    raise SystemExit(main())
