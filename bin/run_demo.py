"""Run a demonstration of the Dragon domain model."""

import sys
from pathlib import Path

ROOT_DIRECTORY = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT_DIRECTORY))

from src.dragon import Dragon  # pylint: disable=wrong-import-position


def main() -> int:
    """Create and print the Wawelski dragon.

    :return: Process exit code.

    Example:
        >>> callable(main)
        True
    """
    dragon = Dragon("Wawelski")
    print(dragon.name)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
