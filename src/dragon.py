"""Dragon domain model."""

import random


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
        self.x: float = x
        self.y: float = y

    def get_position(self) -> str:
        """Return the dragon's current position.

        :return: Position formatted as a tuple string.

        Example:
            >>> dragon = Dragon("Wawelski", x=1, y=2)
            >>> dragon.get_position()
            '(1, 2)'
        """
        return f"({self.x}, {self.y})"
