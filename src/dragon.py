"""Dragon domain model."""


class Dragon:
    """Represent a dragon.

    :param name: Name assigned to the dragon.

    Example:
        >>> dragon = Dragon("Wawelski")
        >>> dragon.name
        'Wawelski'
    """

    def __init__(self, name: str) -> None:
        """Initialize a dragon with a name.

        :param name: Name assigned to the dragon.
        :return: None.

        Example:
            >>> Dragon("Wawelski").name
            'Wawelski'
        """
        self.name = name
