"""Turn-based battle between a dragon and a hero."""

from src.dragon import Dragon
from src.hero import Hero


def fight(dragon: Dragon, hero: Hero) -> Dragon | Hero:
    """Fight in turns until one side dies and return the winner.

    In each turn the dragon strikes first and the hero second; a dead
    side does not strike.

    :param dragon: The attacking dragon.
    :param hero: The defending hero.
    :return: The surviving combatant.

    Example:
        >>> from unittest.mock import patch
        >>> dragon = Dragon("Wawelski")
        >>> hero = Hero("Alice")
        >>> dragon.health, hero.health = 20, 30
        >>> with patch.object(dragon, "deal_damage", return_value=10):
        ...     with patch.object(hero, "deal_damage", return_value=10):
        ...         fight(dragon, hero).name
        'Alice'
        >>> (dragon.health, hero.health)
        (0, 10)
    """
    while True:
        hero.take_damage(dragon.deal_damage())
        if hero.is_dead:
            return dragon
        dragon.take_damage(hero.deal_damage())
        if dragon.is_dead:
            return hero
