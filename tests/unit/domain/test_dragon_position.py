# pylint: disable=missing-module-docstring,missing-function-docstring
# pylint: disable=missing-class-docstring

import unittest
from hypothesis import given, strategies as st

from src.dragon import Dragon
from src.position import Position


class DragonPositionTestCase(unittest.TestCase):

    def test_default_position(self):
        dragon = Dragon("Wawelski")
        self.assertEqual((dragon.x, dragon.y), (0, 0))

    def test_initial_position(self):
        dragon = Dragon("Wawelski", Position(50, 100))
        self.assertEqual((dragon.x, dragon.y), (50, 100))

    def test_initial_position_uses_the_passed_object(self):
        position = Position(50, 100)
        dragon = Dragon("Wawelski", position)
        self.assertIs(dragon.position, position)
        self.assertEqual((dragon.position.x, dragon.position.y), (50, 100))

    def test_coordinate_defaults_are_independent(self):
        dragon = Dragon("Wawelski", Position(x=7))
        self.assertEqual((dragon.x, dragon.y), (7, 0))
        dragon = Dragon("Wawelski", Position(y=5))
        self.assertEqual((dragon.x, dragon.y), (0, 5))

    @given(x=st.integers(), y=st.integers())
    def test_arbitrary_integer_position(self, x: int, y: int):
        dragon = Dragon("Wawelski", Position(x, y))
        self.assertEqual((dragon.x, dragon.y), (x, y))


class DragonGetPositionTestCase(unittest.TestCase):

    def test_get_position_returns_exact_tuple_string(self):
        dragon = Dragon("Wawelski", Position(1, 2))
        self.assertEqual(dragon.get_position(), "(1, 2)")

    @given(x=st.integers(), y=st.integers())
    def test_get_position_preserves_integer_coordinates(
        self, x: int, y: int
    ):
        dragon = Dragon("Wawelski", Position(x, y))
        self.assertEqual(dragon.get_position(), f"({x}, {y})")

    @given(
        x=st.floats(allow_nan=False, allow_infinity=False),
        y=st.floats(allow_nan=False, allow_infinity=False),
    )
    def test_fractional_position(self, x: float, y: float):
        dragon = Dragon("Wawelski", Position(x, y))
        self.assertEqual((dragon.x, dragon.y), (x, y))


class DragonSetPositionTestCase(unittest.TestCase):

    def test_set_position_updates_both_coordinates(self):
        dragon = Dragon("Wawelski", Position(50, 100))
        dragon.set_position(10, 20)
        self.assertEqual((dragon.x, dragon.y), (10, 20))
        self.assertEqual(dragon.get_position(), "(10, 20)")

    @given(x=st.integers(), y=st.integers())
    def test_set_position_accepts_arbitrary_integer_coordinates(
        self, x: int, y: int
    ):
        dragon = Dragon("Wawelski")
        dragon.set_position(x, y)
        self.assertEqual((dragon.position.x, dragon.position.y), (x, y))


class DragonPositionCompositionPropertyTestCase(unittest.TestCase):

    @given(x=st.integers(), y=st.integers())
    def test_mutations_are_synchronized(self, x: int, y: int):
        dragon = Dragon("Wawelski")
        dragon.x = x
        dragon.position.y = y
        self.assertEqual((dragon.position.x, dragon.y), (x, y))
        self.assertEqual(dragon.get_position(), f"({x}, {y})")


class DragonMovementTestCase(unittest.TestCase):

    def test_move_right_updates_only_x(self):
        dragon = Dragon("Wawelski", Position(10, 20))
        dragon.move_right(1)
        self.assertEqual((dragon.x, dragon.y), (11, 20))

    def test_move_left_updates_only_x(self):
        dragon = Dragon("Wawelski", Position(10, 20))
        dragon.move_left(1)
        self.assertEqual((dragon.x, dragon.y), (9, 20))

    def test_move_down_updates_only_y(self):
        dragon = Dragon("Wawelski", Position(10, 20))
        dragon.move_down(1)
        self.assertEqual((dragon.x, dragon.y), (10, 21))

    def test_move_up_updates_only_y(self):
        dragon = Dragon("Wawelski", Position(10, 20))
        dragon.move_up(1)
        self.assertEqual((dragon.x, dragon.y), (10, 19))

    def test_move_horizontally_combines_left_and_right(self):
        dragon = Dragon("Wawelski", Position(10, 20))
        dragon.move_right(1)
        dragon.move_left(2)
        self.assertEqual((dragon.x, dragon.y), (9, 20))

    def test_move_vertically_combines_down_and_up(self):
        dragon = Dragon("Wawelski", Position(10, 20))
        dragon.move_down(1)
        dragon.move_up(2)
        self.assertEqual((dragon.x, dragon.y), (10, 19))

    def test_move_omnidirectionally_combines_all_directions(self):
        dragon = Dragon("Wawelski", Position(10, 20))
        dragon.move_right(1)
        dragon.move_left(2)
        dragon.move_down(3)
        dragon.move_up(4)
        self.assertEqual((dragon.x, dragon.y), (9, 19))

    @given(
        right=st.integers(),
        left=st.integers(),
        down=st.integers(),
        up=st.integers(),
    )
    def test_movement_preserves_coordinate_invariants(
        self,
        right: int,
        left: int,
        down: int,
        up: int,
    ):
        dragon = Dragon("Wawelski", Position(10, 20))
        dragon.move_right(right)
        dragon.move_left(left)
        dragon.move_down(down)
        dragon.move_up(up)
        self.assertEqual(
            (dragon.x, dragon.y),
            (10 + right - left, 20 + down - up),
        )
