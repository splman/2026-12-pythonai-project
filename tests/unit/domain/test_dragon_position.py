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

    @given(x=st.integers(), y=st.integers(), z=st.integers())
    def test_arbitrary_integer_position(self, x: int, y: int, z: int):
        dragon = Dragon("Wawelski", Position(x, y, z))
        self.assertEqual(
            (dragon.x, dragon.y, dragon.z),
            (
                min(1920, max(0, x)),
                min(1080, max(0, y)),
                min(100, max(-100, z)),
            ),
        )


class DragonGetPositionTestCase(unittest.TestCase):
    def test_get_position_returns_exact_tuple_string(self):
        dragon = Dragon("Wawelski", Position(1, 2))
        self.assertEqual(dragon.get_position(), "(1, 2, 0)")

    @given(x=st.integers(0, 1920), y=st.integers(0, 1080))
    def test_get_position_preserves_integer_coordinates(self, x: int, y: int):
        dragon = Dragon("Wawelski", Position(x, y))
        self.assertEqual(dragon.get_position(), f"({x}, {y}, 0)")

    @given(
        x=st.floats(min_value=0, max_value=1920),
        y=st.floats(min_value=0, max_value=1080),
    )
    def test_fractional_position(self, x: float, y: float):
        dragon = Dragon("Wawelski", Position(x, y))
        self.assertEqual((dragon.x, dragon.y), (x, y))


class DragonSetPositionTestCase(unittest.TestCase):
    def test_set_position_updates_both_coordinates(self):
        dragon = Dragon("Wawelski", Position(50, 100))
        dragon.set_position(10, 20)
        self.assertEqual((dragon.x, dragon.y), (10, 20))
        self.assertEqual(dragon.get_position(), "(10, 20, 0)")

    def test_optional_depth_is_updated_or_preserved(self):
        dragon = Dragon("Wawelski", Position(1, 2, 30))
        dragon.set_position(10, 20)
        self.assertEqual(dragon.get_position(), "(10, 20, 30)")
        dragon.set_position(10, 20, -250)
        self.assertEqual(dragon.get_position(), "(10, 20, -100)")

    @given(x=st.integers(), y=st.integers(), z=st.integers())
    def test_set_position_accepts_arbitrary_integer_coordinates(
        self, x: int, y: int, z: int
    ):
        dragon = Dragon("Wawelski")
        dragon.set_position(x, y, z)
        self.assertEqual(
            (dragon.position.x, dragon.position.y, dragon.position.z),
            (
                min(1920, max(0, x)),
                min(1080, max(0, y)),
                min(100, max(-100, z)),
            ),
        )


class DragonPositionCompositionPropertyTestCase(unittest.TestCase):
    @given(x=st.integers(), y=st.integers(), z=st.integers())
    def test_mutations_are_synchronized(self, x: int, y: int, z: int):
        dragon = Dragon("Wawelski")
        dragon.x = x
        dragon.position.y = y
        dragon.z = z
        expected = (
            min(1920, max(0, x)),
            min(1080, max(0, y)),
            min(100, max(-100, z)),
        )
        self.assertEqual(
            (dragon.position.x, dragon.y, dragon.position.z), expected
        )
        self.assertEqual(dragon.get_position(), str(expected))


class DragonMovementTestCase(unittest.TestCase):
    def test_move_forward_and_backward_update_only_depth(self):
        dragon = Dragon("Wawelski", Position(10, 20, 5))
        dragon.move_forward(10)
        self.assertEqual((dragon.x, dragon.y, dragon.z), (10, 20, 15))
        dragon.move_backward(20)
        self.assertEqual((dragon.x, dragon.y, dragon.z), (10, 20, -5))

    def test_movement_clamps_at_each_boundary(self):
        dragon = Dragon("Wawelski", Position(10, 20, 0))
        dragon.move_left(100)
        dragon.move_up(100)
        dragon.move_backward(250)
        self.assertEqual((dragon.x, dragon.y, dragon.z), (0, 0, -100))
        dragon.move_right(3000)
        dragon.move_down(3000)
        dragon.move_forward(500)
        self.assertEqual((dragon.x, dragon.y, dragon.z), (1920, 1080, 100))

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
        depth=st.tuples(st.integers(), st.integers()),
    )
    def test_movement_preserves_coordinate_invariants(
        self,
        right: int,
        left: int,
        down: int,
        up: int,
        depth: tuple[int, int],
    ):
        dragon = Dragon("Wawelski", Position(10, 20))
        forward, backward = depth
        dragon.move_right(right)
        dragon.move_left(left)
        dragon.move_down(down)
        dragon.move_up(up)
        dragon.move_forward(forward)
        dragon.move_backward(backward)
        self.assertEqual(
            (dragon.x, dragon.y, dragon.z),
            (
                min(1920, max(0, min(1920, max(0, 10 + right)) - left)),
                min(1080, max(0, min(1080, max(0, 20 + down)) - up)),
                min(
                    100,
                    max(-100, min(100, max(-100, forward)) - backward),
                ),
            ),
        )
