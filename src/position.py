"""Position of an object in two-dimensional space."""


class Position:
    """Hold mutable horizontal and vertical coordinates.

    Example:
        >>> position = Position(1, 2)
        >>> (position.x, position.y)
        (1, 2)
        >>> str(position)
        '(1, 2)'
    """

    def __init__(self, x: float = 0, y: float = 0) -> None:
        """Initialize coordinates, defaulting independently to zero.

        Example:
            >>> Position(y=5).x
            0
        """
        self.x: float = x
        self.y: float = y

    def __str__(self) -> str:
        """Format the current coordinates as a tuple string.

        Example:
            >>> str(Position(1, 2))
            '(1, 2)'
        """
        return f"({self.x}, {self.y})"
