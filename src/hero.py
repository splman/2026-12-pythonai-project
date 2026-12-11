"""Hero domain model."""

import random

from src.position import Position


class Hero:
    """Represent a hero.

    :param name: Name assigned to the hero.
    :param position: Initial position.
    :param character_class: Class of the hero, "Warrior" by default.
    :raises ValueError: If the name is missing or blank.

    Example:
        >>> hero = Hero("Alice")
        >>> hero.name
        'Alice'
        >>> 25 <= hero.health <= 75
        True
        >>> hero.character_class
        'Warrior'
        >>> (hero.x, hero.y)
        (0, 0)
        >>> Hero()
        Traceback (most recent call last):
        ValueError: Hero name is required
    """

    def __init__(
        self,
        name: str | None = None,
        position: Position | None = None,
        character_class: str = "Warrior",
    ) -> None:
        """Initialize a hero with a name, position, and class.

        :param name: Name assigned to the hero.
        :param position: Position object assigned at creation.
        :param character_class: Class of the hero.
        :return: None.
        :raises ValueError: If the name is missing or blank.

        Example:
            >>> hero = Hero("Alice", Position(1, 2), "Mage")
            >>> (hero.get_position(), hero.character_class)
            ('(1, 2, 0)', 'Mage')
        """
        if name is None or not name.strip():
            raise ValueError("Hero name is required")

        self.name = name
        self.character_class = character_class
        self.health: int = random.randint(25, 75)
        self.gold: int = 0
        self.dropped_gold: int = 0
        self.last_position: str | None = None
        self.position: Position = (
            position if position is not None else Position()
        )

    @property
    def x(self) -> float:
        """Return the horizontal coordinate.

        Example:
            >>> Hero("Alice", Position(1)).x
            1
        """
        return self.position.x

    @property
    def y(self) -> float:
        """Return the vertical coordinate.

        Example:
            >>> Hero("Alice", Position(y=2)).y
            2
        """
        return self.position.y

    @property
    def z(self) -> float:
        """Return the depth coordinate.

        Example:
            >>> Hero("Alice", Position(z=-2)).z
            -2
        """
        return self.position.z

    def get_position(self) -> str:
        """Return the hero's current position.

        Example:
            >>> Hero("Alice", Position(1, 2)).get_position()
            '(1, 2, 0)'
        """
        return str(self.position)

    def set_position(
        self, x: float, y: float, z: float | None = None
    ) -> None:
        """Set x and y, preserving z unless explicitly provided.

        Example:
            >>> hero = Hero("Alice")
            >>> hero.set_position(10, 20)
            >>> hero.get_position()
            '(10, 20, 0)'
        """
        self.position.x = x
        self.position.y = y
        if z is not None:
            self.position.z = z

    def move_right(self, distance: float) -> None:
        """Move the hero right by a distance.

        Example:
            >>> hero = Hero("Alice", Position(10, 20))
            >>> hero.move_right(1)
            >>> hero.get_position()
            '(11, 20, 0)'
        """
        self.position.x += distance

    def move_left(self, distance: float) -> None:
        """Move the hero left by a distance.

        Example:
            >>> hero = Hero("Alice", Position(10, 20))
            >>> hero.move_left(2)
            >>> hero.get_position()
            '(8, 20, 0)'
        """
        self.position.x -= distance

    def move_down(self, distance: float) -> None:
        """Move the hero down by a distance.

        Example:
            >>> hero = Hero("Alice", Position(10, 20))
            >>> hero.move_down(3)
            >>> hero.get_position()
            '(10, 23, 0)'
        """
        self.position.y += distance

    def move_up(self, distance: float) -> None:
        """Move the hero up by a distance.

        Example:
            >>> hero = Hero("Alice", Position(10, 20))
            >>> hero.move_up(4)
            >>> hero.get_position()
            '(10, 16, 0)'
        """
        self.position.y -= distance

    def deal_damage(self) -> int:
        """Return a random damage value between 1 and 12, inclusive.

        Example:
            >>> from unittest.mock import patch
            >>> with patch("src.hero.random.randint", side_effect=[50, 7]):
            ...     Hero("Alice").deal_damage()
            7
        """
        return random.randint(1, 12)

    def take_damage(self, damage: int) -> None:
        """Reduce health without going below zero; die at zero health.

        :param damage: Non-negative amount of damage to take.
        :return: None.
        :raises ValueError: If damage is negative.

        Example:
            >>> hero = Hero("Alice")
            >>> hero.health = 3
            >>> hero.take_damage(2)
            >>> hero.health
            1
        """
        if damage < 0:
            raise ValueError("Damage cannot be negative")
        was_dead = self.is_dead
        self.health = max(0, self.health - damage)
        if self.is_dead and not was_dead:
            self.die()

    def die(self) -> str:
        """Drop all gold, remember the last position, and describe the death.

        :return: Message with the dropped gold and the last position.

        Example:
            >>> hero = Hero("Alice", Position(1, 2))
            >>> hero.gold = 30
            >>> hero.die()
            'Hero Alice died at (1, 2, 0), 30 gold dropped'
            >>> (hero.gold, hero.dropped_gold, hero.last_position)
            (0, 30, '(1, 2, 0)')
        """
        self.dropped_gold = self.gold
        self.gold = 0
        self.last_position = self.get_position()
        return (
            f"Hero {self.name} died at {self.last_position}, "
            f"{self.dropped_gold} gold dropped"
        )

    @property
    def is_dead(self) -> bool:
        """Return whether the hero has no health remaining.

        Example:
            >>> hero = Hero("Alice")
            >>> hero.health = 0
            >>> hero.is_dead
            True
        """
        return self.health <= 0

    @property
    def texture(self) -> str:
        """Return the texture path matching the hero's life state.

        Example:
            >>> hero = Hero("Alice")
            >>> hero.texture
            'img/alice/alive.png'
            >>> hero.health = 0
            >>> hero.texture
            'img/alice/dead.png'
        """
        if self.is_dead:
            return "img/alice/dead.png"
        return "img/alice/alive.png"
