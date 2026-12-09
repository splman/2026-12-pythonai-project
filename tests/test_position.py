"""Unit tests for composed dragon positions."""

import unittest

from src.dragon import Dragon
from src.position import Position


class PositionTestCase(unittest.TestCase):
    """Test positions independently from dragons.

    Example:
        >>> str(Position(1, 2))
        '(1, 2)'
    """

    def test_default_and_explicit_coordinates(self) -> None:
        """Preserve default and explicitly provided coordinates.

        Example:
            >>> position = Position(y=2)
            >>> (position.x, position.y)
            (0, 2)
        """
        self.assertEqual((Position().x, Position().y), (0, 0))
        position = Position(-1.5, 2)
        self.assertEqual((position.x, position.y), (-1.5, 2))
        self.assertEqual(str(position), "(-1.5, 2)")


class DragonPositionCompositionTestCase(unittest.TestCase):
    """Test synchronization between a dragon and its position object.

    Example:
        >>> dragon = Dragon("Wawelski", Position(1, 2))
        >>> isinstance(dragon.position, Position)
        True
    """

    def test_coordinates_are_synchronized_in_both_directions(self) -> None:
        """Expose a single source of truth through both interfaces.

        Example:
            >>> dragon = Dragon("Wawelski")
            >>> dragon.position.x = 4
            >>> dragon.x
            4
        """
        dragon = Dragon("Wawelski", Position(1, 2))
        self.assertIsInstance(dragon.position, Position)
        self.assertEqual((dragon.position.x, dragon.position.y), (1, 2))
        dragon.x, dragon.y = 3, 4
        self.assertEqual((dragon.position.x, dragon.position.y), (3, 4))
        dragon.position.x, dragon.position.y = -1.5, 6
        self.assertEqual((dragon.x, dragon.y), (-1.5, 6))
        self.assertEqual(dragon.get_position(), "(-1.5, 6)")

    def test_dragons_have_independent_positions(self) -> None:
        """Do not share a mutable position between dragons.

        Example:
            >>> first, second = Dragon("A"), Dragon("B")
            >>> first.position is second.position
            False
        """
        first, second = Dragon("A"), Dragon("B")
        self.assertIsNot(first.position, second.position)
        first.x = 5
        self.assertEqual(second.get_position(), "(0, 0)")
