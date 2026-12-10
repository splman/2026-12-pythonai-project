"""Run a demonstration of the Dragon domain model."""

import sys
from pathlib import Path

ROOT_DIRECTORY = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT_DIRECTORY))

# pylint: disable=wrong-import-position
from bin._environment import require_virtual_environment  # noqa: E402
from src.main import main as run_application  # noqa: E402


def main() -> int:
    """Run the complete Wawelski dragon use case.

    :return: Process exit code.

    Example:
        >>> callable(main)
        True
    """
    return run_application()


if __name__ == "__main__":
    require_virtual_environment()
    raise SystemExit(main())
