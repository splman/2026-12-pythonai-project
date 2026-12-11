"""Application entry point for the Dragon demo."""

import random

from src.dragon import Dragon
from src.gold_drop_generator import GoldDropGenerator
from src.position import Position


def main() -> int:
    """Create, move, and display the Wawelski dragon.

    :return: Process exit code.

    Example:
        >>> from unittest.mock import patch
        >>> with patch(
        ...     "src.dragon.random.randint", side_effect=[75, 12, 42]
        ... ):
        ...     main()
        Wawelski
        Missing-name example: Dragon name is required
        (50, 100, 0)
        (10, 20, 0)
        (0, 40, 0)
        (15, 40, 0)
        (30, 35, 0)
        (30, 40, 0)
        Flight: (30, 40, 10)
        Dive: (30, 40, -5)
        Damage: 12
        Health after 10 damage: 65
        Is dead: False
        Health after 20 damage: 45
        Is dead: False
        Health after 30 damage: 15
        Is dead: False
        Health after 40 damage: 0
        Dragon Wawelski is dead
        42 gold dropped
        Is dead: True
        Health after 50 damage: 0
        Is dead: True
        0
    """
    dragon = Dragon("Wawelski", Position(50, 100))
    death_message_displayed = False
    print(dragon.name)
    try:
        Dragon()
    except ValueError as error:
        print(f"Missing-name example: {error}")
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
    dragon.move_forward(10)
    print(f"Flight: {dragon.get_position()}")
    dragon.move_backward(15)
    print(f"Dive: {dragon.get_position()}")
    print(f"Damage: {dragon.deal_damage()}")
    for damage in (10, 20, 30, 40, 50):
        dragon.take_damage(damage)
        print(f"Health after {damage} damage: {dragon.health}")
        if dragon.is_dead and not death_message_displayed:
            display_death_message(dragon)
            death_message_displayed = True
        print(f"Is dead: {dragon.is_dead}")
    return 0


def display_death_message(dragon: Dragon) -> None:
    """Display a message when the dragon has died.

    :param dragon: Dragon whose death state should be displayed.
    :return: None.

    Example:
        >>> from unittest.mock import patch
        >>> dragon = Dragon("Wawelski")
        >>> dragon.health = 0
        >>> with patch("src.main.random.randint", return_value=25):
        ...     display_death_message(dragon)
        Dragon Wawelski is dead
        25 gold dropped
    """
    if dragon.is_dead:
        print(f"Dragon {dragon.name} is dead")
        generator = GoldDropGenerator(random.randint)
        print(f"{generator.generate()} gold dropped")


if __name__ == "__main__":
    raise SystemExit(main())
