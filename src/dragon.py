"""Dragon domain model."""

import random

from src.position import Position


class Dragon:
    """Represent a dragon.

    :param name: Name assigned to the dragon.
    :param x: Initial horizontal coordinate.
    :param y: Initial vertical coordinate.
    :raises ValueError: If the name is missing or blank.

    Example:
        >>> dragon = Dragon("Wawelski")
        >>> dragon.name
        'Wawelski'
        >>> 50 <= dragon.health <= 100
        True
        >>> (dragon.x, dragon.y)
        (0, 0)
        >>> dragon = Dragon("Wawelski", x=50, y=100)
        >>> (dragon.x, dragon.y)
        (50, 100)
        >>> Dragon()
        Traceback (most recent call last):
        ValueError: Dragon name is required
    """

    def __init__(
        self, name: str | None = None, x: float = 0, y: float = 0
    ) -> None:
        """Initialize a dragon with a name and position.

        :param name: Name assigned to the dragon.
        :param x: Initial horizontal coordinate.
        :param y: Initial vertical coordinate.
        :return: None.
        :raises ValueError: If the name is missing or blank.

        Example:
            >>> Dragon("Wawelski").name
            'Wawelski'
        """
        if name is None or not name.strip():
            raise ValueError("Dragon name is required")

        self.name = name
        self.health: int = random.randint(50, 100)
        self.position: Position = Position(x, y)

    @property
    def x(self) -> float:
        """Return the horizontal coordinate of the composed position.

        Example:
            >>> Dragon("Wawelski", x=1).x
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
            >>> Dragon("Wawelski", y=2).y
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

    def get_position(self) -> str:
        """Return the dragon's current position.

        :return: Position formatted as a tuple string.

        Example:
            >>> dragon = Dragon("Wawelski", x=1, y=2)
            >>> dragon.get_position()
            '(1, 2)'
        """
        return str(self.position)
