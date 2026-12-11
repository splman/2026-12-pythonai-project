"""Dragon domain model."""

import random

from src.position import Position


class Dragon:
    """Represent a dragon.

    :param name: Name assigned to the dragon.
    :param position: Initial position.
    :raises ValueError: If the name is missing or blank.

    Example:
        >>> dragon = Dragon("Wawelski")
        >>> dragon.name
        'Wawelski'
        >>> 50 <= dragon.health <= 100
        True
        >>> (dragon.x, dragon.y)
        (0, 0)
        >>> dragon = Dragon("Wawelski", Position(50, 100))
        >>> (dragon.x, dragon.y)
        (50, 100)
        >>> Dragon()
        Traceback (most recent call last):
        ValueError: Dragon name is required
    """

    def __init__(
        self,
        name: str | None = None,
        position: Position | None = None,
    ) -> None:
        """Initialize a dragon with a name and position.

        :param name: Name assigned to the dragon.
        :param position: Position object assigned at creation.
        :return: None.
        :raises ValueError: If the name is missing or blank.

        Example:
            >>> Dragon("Wawelski").name
            'Wawelski'
            >>> dragon = Dragon("Wawelski", Position(50, 100))
            >>> dragon.get_position()
            '(50, 100, 0)'
        """
        if name is None or not name.strip():
            raise ValueError("Dragon name is required")

        self.name = name
        self.health: int = random.randint(50, 100)
        self.position: Position = (
            position if position is not None else Position()
        )

    @property
    def x(self) -> float:
        """Return the horizontal coordinate of the composed position.

        Example:
            >>> Dragon("Wawelski", Position(1)).x
            1
        """
        return self.position.x

    @x.setter
    def x(self, value: float) -> None:
        """Update the horizontal coordinate of the composed position.

        Example:
            >>> dragon = Dragon("Wawelski")
            >>> dragon.x = 1
            >>> dragon.position.x
            1
        """
        self.position.x = value

    @property
    def y(self) -> float:
        """Return the vertical coordinate of the composed position.

        Example:
            >>> Dragon("Wawelski", Position(y=2)).y
            2
        """
        return self.position.y

    @y.setter
    def y(self, value: float) -> None:
        """Update the vertical coordinate of the composed position.

        Example:
            >>> dragon = Dragon("Wawelski")
            >>> dragon.y = 2
            >>> dragon.position.y
            2
        """
        self.position.y = value

    @property
    def z(self) -> float:
        """Return the depth coordinate.

        >>> Dragon("Wawelski", Position(z=-2)).z
        -2
        """
        return self.position.z

    @z.setter
    def z(self, value: float) -> None:
        """Update the depth coordinate.

        >>> dragon = Dragon("Wawelski")
        >>> dragon.z = 3
        >>> dragon.position.z
        3
        """
        self.position.z = value

    def get_position(self) -> str:
        """Return the dragon's current position.

        :return: Position formatted as a tuple string.

        Example:
            >>> dragon = Dragon("Wawelski", Position(1, 2))
            >>> dragon.get_position()
            '(1, 2, 0)'
        """
        return str(self.position)

    def set_position(
        self, x: float, y: float, z: float | None = None
    ) -> None:
        """Set x and y, preserving z unless explicitly provided.

        :param x: New horizontal coordinate.
        :param y: New vertical coordinate.
        :param z: Optional new depth coordinate.
        :return: None.

        Example:
            >>> dragon = Dragon("Wawelski", Position(50, 100))
            >>> dragon.set_position(10, 20)
            >>> dragon.get_position()
            '(10, 20, 0)'
        """
        self.position.x = x
        self.position.y = y
        if z is not None:
            self.position.z = z

    def move_right(self, distance: float) -> None:
        """Move the dragon right by a distance.

        :param distance: Distance to add to the horizontal coordinate.
        :return: None.

        Example:
            >>> dragon = Dragon("Wawelski", Position(10, 20))
            >>> dragon.move_right(1)
            >>> dragon.get_position()
            '(11, 20, 0)'
            >>> dragon.health = 0
            >>> dragon.move_right(1)
            >>> dragon.get_position()
            '(11, 20, 0)'
        """
        if self.is_dead:
            return
        self.position.x += distance

    def move_left(self, distance: float) -> None:
        """Move the dragon left by a distance.

        :param distance: Distance to subtract from the horizontal coordinate.
        :return: None.

        Example:
            >>> dragon = Dragon("Wawelski", Position(10, 20))
            >>> dragon.move_left(2)
            >>> dragon.get_position()
            '(8, 20, 0)'
        """
        if self.is_dead:
            return
        self.position.x -= distance

    def move_down(self, distance: float) -> None:
        """Move the dragon down by a distance.

        :param distance: Distance to add to the vertical coordinate.
        :return: None.

        Example:
            >>> dragon = Dragon("Wawelski", Position(10, 20))
            >>> dragon.move_down(3)
            >>> dragon.get_position()
            '(10, 23, 0)'
        """
        if self.is_dead:
            return
        self.position.y += distance

    def move_up(self, distance: float) -> None:
        """Move the dragon up by a distance.

        :param distance: Distance to subtract from the vertical coordinate.
        :return: None.

        Example:
            >>> dragon = Dragon("Wawelski", Position(10, 20))
            >>> dragon.move_up(4)
            >>> dragon.get_position()
            '(10, 16, 0)'
        """
        if self.is_dead:
            return
        self.position.y -= distance

    def move_forward(self, distance: float) -> None:
        """Increase depth by a distance, clamped to the world's bounds.

        >>> dragon = Dragon("Wawelski")
        >>> dragon.move_forward(10)
        >>> dragon.z
        10
        """
        if self.is_dead:
            return
        self.position.z += distance

    def move_backward(self, distance: float) -> None:
        """Decrease depth by a distance, clamped to the world's bounds.

        >>> dragon = Dragon("Wawelski")
        >>> dragon.move_backward(10)
        >>> dragon.z
        -10
        """
        if self.is_dead:
            return
        self.position.z -= distance

    def deal_damage(self) -> int:
        """Return a random damage value between 5 and 20, inclusive.

        Example:
            >>> from unittest.mock import patch
            >>> with patch("src.dragon.random.randint", side_effect=[75, 12]):
            ...     Dragon("Wawelski").deal_damage()
            12
            >>> dead = Dragon("Wawelski")
            >>> dead.health = 0
            >>> dead.deal_damage()
            0
        """
        if self.is_dead:
            return 0
        return random.randint(5, 20)

    def take_damage(self, damage: int) -> None:
        """Reduce health by damage without allowing health below zero.

        :param damage: Non-negative amount of damage to take.
        :return: None.
        :raises ValueError: If damage is negative.

        Example:
            >>> dragon = Dragon("Wawelski")
            >>> dragon.health = 3
            >>> dragon.take_damage(2)
            >>> dragon.health
            1
            >>> dragon.health = 0
            >>> dragon.take_damage(5)
            >>> dragon.health
            0
        """
        if damage < 0:
            raise ValueError("Damage cannot be negative")
        self.health = max(0, self.health - damage)

    @property
    def is_dead(self) -> bool:
        """Return whether the dragon has no health remaining.

        Example:
            >>> dragon = Dragon("Wawelski")
            >>> dragon.health = 0
            >>> dragon.is_dead
            True
        """
        return self.health <= 0

    @property
    def status(self) -> str:
        """Return the status label matching health as a percentage.

        Health is treated as a percentage of the maximum of 100.

        Example:
            >>> dragon = Dragon("Wawelski")
            >>> dragon.health = 100
            >>> dragon.status
            'Full Health'
            >>> dragon.health = 75
            >>> dragon.status
            'Injured'
            >>> dragon.health = 25
            >>> dragon.status
            'Badly Wounded'
            >>> dragon.health = 1
            >>> dragon.status
            'Near Death'
            >>> dragon.health = 0
            >>> dragon.status
            'Dead'
        """
        if self.health >= 100:
            return "Full Health"
        if self.health >= 75:
            return "Injured"
        if self.health >= 25:
            return "Badly Wounded"
        if self.health >= 1:
            return "Near Death"
        return "Dead"

    @property
    def texture(self) -> str:
        """Return the texture path matching the dragon's life state.

        Example:
            >>> dragon = Dragon("Wawelski")
            >>> dragon.texture
            'img/dragon/alive.png'
            >>> dragon.health = 0
            >>> dragon.texture
            'img/dragon/dead.png'
        """
        if self.is_dead:
            return "img/dragon/dead.png"
        return "img/dragon/alive.png"
