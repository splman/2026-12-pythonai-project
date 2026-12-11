# pylint: disable=missing-module-docstring,missing-function-docstring
# pylint: disable=missing-class-docstring

import unittest
from hypothesis import given, strategies as st

from src.dragon import Dragon
from src.position import Position


class PositionTestCase(unittest.TestCase):
    def test_default_and_explicit_coordinates(self):
        position = Position()
        self.assertEqual((position.x, position.y, position.z), (0, 0, 0))
        position = Position(1.5, 2, -3)
        self.assertEqual((position.x, position.y, position.z), (1.5, 2, -3))
        self.assertEqual(str(position), "(1.5, 2, -3)")

    def test_depth_edges_on_creation_and_assignment(self):
        for value, expected in (
            (-101, -100), (-100, -100), (100, 100), (101, 100)
        ):
            with self.subTest(value=value):
                self.assertEqual(Position(z=value).z, expected)
                position = Position()
                position.z = value
                self.assertEqual(position.z, expected)

    @given(
        x=st.floats(allow_nan=False, allow_infinity=False),
        y=st.floats(allow_nan=False, allow_infinity=False),
        z=st.floats(allow_nan=False, allow_infinity=False),
    )
    def test_finite_coordinates_are_clamped_on_creation_and_assignment(
        self, x: float, y: float, z: float
    ):
        expected = (
            min(1920, max(0, x)),
            min(1080, max(0, y)),
            min(100, max(-100, z)),
        )
        position = Position(x, y, z)
        self.assertEqual((position.x, position.y, position.z), expected)
        position = Position()
        position.x, position.y, position.z = x, y, z
        self.assertEqual((position.x, position.y, position.z), expected)


class DragonPositionCompositionTestCase(unittest.TestCase):
    def test_coordinates_are_synchronized_in_both_directions(self):
        dragon = Dragon("Wawelski", Position(1, 2))
        self.assertIsInstance(dragon.position, Position)
        self.assertEqual((dragon.position.x, dragon.position.y), (1, 2))
        dragon.x, dragon.y = 3, 4
        self.assertEqual((dragon.position.x, dragon.position.y), (3, 4))
        dragon.position.x, dragon.position.y = 1.5, 6
        dragon.z = -5
        self.assertEqual(
            (dragon.x, dragon.y, dragon.position.z), (1.5, 6, -5)
        )
        self.assertEqual(dragon.get_position(), "(1.5, 6, -5)")

    def test_dragons_have_independent_positions(self):
        first, second = Dragon("A"), Dragon("B")
        self.assertIsNot(first.position, second.position)
        first.x = 5
        self.assertEqual(second.get_position(), "(0, 0, 0)")
