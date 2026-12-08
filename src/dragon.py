"""Dragon domain model."""

import random


class Dragon:
    """Represent a dragon.

    :param name: Name assigned to the dragon.
    :raises ValueError: If the name is missing or blank.

    Example:
        >>> dragon = Dragon("Wawelski")
        >>> dragon.name
        'Wawelski'
        >>> 50 <= dragon.health <= 100
        True
        >>> Dragon()
        Traceback (most recent call last):
        ValueError: Dragon name is required
    """

    def __init__(self, name: str | None = None) -> None:
        """Initialize a dragon with a name.

        :param name: Name assigned to the dragon.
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
