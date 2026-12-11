"""Bounded position of an object in three-dimensional space."""


class Position:
    """Hold mutable coordinates within the game world's bounds.

    Example:
        >>> position = Position(1, 2)
        >>> (position.x, position.y, position.z)
        (1, 2, 0)
        >>> str(position)
        '(1, 2, 0)'
    """

    def __init__(
        self, x: float = 0, y: float = 0, z: float = 0
    ) -> None:
        """Initialize coordinates, defaulting independently to zero.

        Example:
            >>> Position(y=5).x
            0
        """
        self.x: float = x
        self.y: float = y
        self.z: float = z

    @property
    def x(self) -> float:
        """Return the horizontal coordinate.

        >>> Position(3).x
        3
        """
        return self._x

    @x.setter
    def x(self, value: float) -> None:
        """Clamp the horizontal coordinate.

        >>> position = Position()
        >>> position.x = 2000
        >>> position.x
        1920
        """
        self._x = min(1920, max(0, value))

    @property
    def y(self) -> float:
        """Return the vertical coordinate.

        >>> Position(y=3).y
        3
        """
        return self._y

    @y.setter
    def y(self, value: float) -> None:
        """Clamp the vertical coordinate.

        >>> position = Position()
        >>> position.y = -1
        >>> position.y
        0
        """
        self._y = min(1080, max(0, value))

    @property
    def z(self) -> float:
        """Return the depth coordinate.

        >>> Position(z=-3).z
        -3
        """
        return self._z

    @z.setter
    def z(self, value: float) -> None:
        """Clamp the depth coordinate.

        >>> position = Position()
        >>> position.z = -101
        >>> position.z
        -100
        """
        self._z = min(100, max(-100, value))

    def __str__(self) -> str:
        """Format the current coordinates as a tuple string.

        Example:
            >>> str(Position(1, 2))
            '(1, 2, 0)'
        """
        return f"({self.x}, {self.y}, {self.z})"
