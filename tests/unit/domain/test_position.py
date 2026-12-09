# pylint: disable=missing-module-docstring,missing-function-docstring
# pylint: disable=missing-class-docstring

import unittest
from hypothesis import given, strategies as st

from src.dragon import Dragon
from src.position import Position


class PositionTestCase(unittest.TestCase):

    def test_default_and_explicit_coordinates(self):
        self.assertEqual((Position().x, Position().y), (0, 0))
        position = Position(-1.5, 2)
        self.assertEqual((position.x, position.y), (-1.5, 2))
        self.assertEqual(str(position), "(-1.5, 2)")

    @given(
        x=st.floats(allow_nan=False, allow_infinity=False),
        y=st.floats(allow_nan=False, allow_infinity=False),
    )
    def test_arbitrary_finite_coordinates_are_preserved(
        self, x: float, y: float
    ):
        position = Position(x, y)
        self.assertEqual((position.x, position.y), (x, y))


class DragonPositionCompositionTestCase(unittest.TestCase):

    def test_coordinates_are_synchronized_in_both_directions(self):
        dragon = Dragon("Wawelski", Position(1, 2))
        self.assertIsInstance(dragon.position, Position)
        self.assertEqual((dragon.position.x, dragon.position.y), (1, 2))
        dragon.x, dragon.y = 3, 4
        self.assertEqual((dragon.position.x, dragon.position.y), (3, 4))
        dragon.position.x, dragon.position.y = -1.5, 6
        self.assertEqual((dragon.x, dragon.y), (-1.5, 6))
        self.assertEqual(dragon.get_position(), "(-1.5, 6)")

    def test_dragons_have_independent_positions(self):
        first, second = Dragon("A"), Dragon("B")
        self.assertIsNot(first.position, second.position)
        first.x = 5
        self.assertEqual(second.get_position(), "(0, 0)")
