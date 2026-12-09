"""Application entry point for the Dragon demo."""

from src.dragon import Dragon


def main() -> int:
    """Create, move, and display the Wawelski dragon.

    :return: Process exit code.

    Example:
        >>> main()
        Wawelski
        (0, 0)
        (1, 1)
        0
    """
    dragon = Dragon("Wawelski", x=0, y=0)
    print(dragon.name)
    print(dragon.get_position())
    dragon.x += 1
    dragon.y += 1
    print(dragon.get_position())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())