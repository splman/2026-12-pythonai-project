"""Application entry point for the Dragon demo."""

from src.dragon import Dragon
from src.position import Position


def main() -> int:
    """Create, move, and display the Wawelski dragon.

    :return: Process exit code.

    Example:
        >>> main()
        Wawelski
        (50, 100)
        (10, 20)
        0
    """
    dragon = Dragon("Wawelski", Position(50, 100))
    print(dragon.name)
    print(dragon.get_position())
    dragon.set_position(10, 20)
    print(dragon.get_position())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())