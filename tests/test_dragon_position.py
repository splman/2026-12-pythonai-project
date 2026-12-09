"""Tests for a dragon's initial position."""

import unittest

from hypothesis import given, strategies as st

from src.dragon import Dragon


class DragonPositionTestCase(unittest.TestCase):
    """Test the initial position of a dragon.

    Example:
        >>> dragon = Dragon("Wawelski", x=50, y=100)
        >>> (dragon.x, dragon.y)
        (50, 100)
    """

    def test_default_position(self) -> None:
        """A dragon starts at the screen origin by default.

        Example:
            >>> (Dragon("Wawelski").x, Dragon("Wawelski").y)
            (0, 0)
        """
        dragon = Dragon("Wawelski")
        self.assertEqual((dragon.x, dragon.y), (0, 0))

    def test_initial_position(self) -> None:
        """A dragon can start at specified coordinates.

        Example:
            >>> dragon = Dragon("Wawelski", x=50, y=100)
            >>> dragon.x
            50
        """
        dragon = Dragon("Wawelski", x=50, y=100)
        self.assertEqual((dragon.x, dragon.y), (50, 100))

    def test_coordinate_defaults_are_independent(self) -> None:
        """Each omitted coordinate defaults to zero.

        Example:
            >>> Dragon("Wawelski", y=5).x
            0
        """
        dragon = Dragon("Wawelski", x=7)
        self.assertEqual((dragon.x, dragon.y), (7, 0))
        dragon = Dragon("Wawelski", y=5)
        self.assertEqual((dragon.x, dragon.y), (0, 5))

    @given(x=st.integers(), y=st.integers())
    def test_arbitrary_integer_position(self, x: int, y: int) -> None:
        """Initial coordinates are preserved, including negative values.

        Example:
            >>> dragon = Dragon("Wawelski", x=-3, y=2)
            >>> (dragon.x, dragon.y)
            (-3, 2)
        """
        dragon = Dragon("Wawelski", x=x, y=y)
        self.assertEqual((dragon.x, dragon.y), (x, y))


class DragonGetPositionTestCase(unittest.TestCase):
    """Test retrieval of a dragon's current position.

    Example:
        >>> dragon = Dragon("Wawelski", x=1, y=2)
        >>> dragon.get_position()
        '(1, 2)'
    """

    def test_get_position_returns_exact_tuple_string(self) -> None:
        """Return coordinates as an exact tuple-style string.

        Example:
            >>> Dragon("Wawelski", x=1, y=2).get_position()
            '(1, 2)'
        """
        dragon = Dragon("Wawelski", x=1, y=2)

        self.assertEqual(dragon.get_position(), "(1, 2)")

    @given(x=st.integers(), y=st.integers())
    def test_get_position_preserves_integer_coordinates(
        self, x: int, y: int
    ) -> None:
        """Format any pair of integer coordinates consistently.

        Example:
            >>> Dragon("Wawelski", x=-3, y=2).get_position()
            '(-3, 2)'
        """
        dragon = Dragon("Wawelski", x=x, y=y)

        self.assertEqual(dragon.get_position(), f"({x}, {y})")

    @given(
        x=st.floats(allow_nan=False, allow_infinity=False),
        y=st.floats(allow_nan=False, allow_infinity=False),
    )
    def test_fractional_position(self, x: float, y: float) -> None:
        """Initial finite floating-point coordinates are preserved.

        Example:
            >>> Dragon("Wawelski", x=1.5).x
            1.5
        """
        dragon = Dragon("Wawelski", x=x, y=y)
        self.assertEqual((dragon.x, dragon.y), (x, y))


class DragonPositionCompositionPropertyTestCase(unittest.TestCase):
    """Test that both interfaces share the same coordinates.

    Example:
        >>> dragon = Dragon("Wawelski")
        >>> dragon.position.x = 3
        >>> dragon.get_position()
        '(3, 0)'
    """

    @given(x=st.integers(), y=st.integers())
    def test_mutations_are_synchronized(self, x: int, y: int) -> None:
        """Preserve arbitrary coordinates through either interface.

        Example:
            >>> dragon = Dragon("Wawelski")
            >>> dragon.x = -3
            >>> dragon.position.y = 2
            >>> dragon.get_position()
            '(-3, 2)'
        """
        dragon = Dragon("Wawelski")
        dragon.x = x
        dragon.position.y = y
        self.assertEqual((dragon.position.x, dragon.y), (x, y))
        self.assertEqual(dragon.get_position(), f"({x}, {y})")
