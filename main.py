"""Application entry point for the Dragon demo."""

from src.dragon import Dragon
from src.position import Position


def main() -> int:
    """Create, move, and display the Wawelski dragon.

    :return: Process exit code.

    Example:
        >>> from unittest.mock import patch
        >>> with patch("src.dragon.random.randint", side_effect=[75, 12]):
        ...     main()
        Wawelski
        (50, 100)
        (10, 20)
        (0, 40)
        (5, 40)
        (20, 35)
        (20, 40)
        Damage: 12
        Health after 10 damage: 65
        Is dead: False
        Health after 20 damage: 45
        Is dead: False
        Health after 30 damage: 15
        Is dead: False
        Health after 40 damage: 0
        Is dead: True
        Health after 50 damage: 0
        Is dead: True
        0
    """
    dragon = Dragon("Wawelski", Position(50, 100))
    print(dragon.name)
    print(dragon.get_position())
    dragon.set_position(10, 20)
    print(dragon.get_position())
    dragon.move_left(10)
    dragon.move_down(20)
    print(dragon.get_position())
    dragon.move_left(10)
    dragon.move_right(15)
    print(dragon.get_position())
    dragon.move_right(15)
    dragon.move_up(5)
    print(dragon.get_position())
    dragon.move_down(5)
    print(dragon.get_position())
    print(f"Damage: {dragon.deal_damage()}")
    for damage in (10, 20, 30, 40, 50):
        dragon.take_damage(damage)
        print(f"Health after {damage} damage: {dragon.health}")
        print(f"Is dead: {dragon.is_dead}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
