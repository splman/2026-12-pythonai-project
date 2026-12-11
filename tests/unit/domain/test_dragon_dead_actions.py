# pylint: disable=missing-module-docstring,missing-function-docstring
# pylint: disable=missing-class-docstring
import unittest

from hypothesis import given, strategies as st

from src.dragon import Dragon
from src.position import Position


class DeadDragonActionsTestCase(unittest.TestCase):
    def setUp(self):
        self.dragon = Dragon("Wawelski", Position(50, 100, 0))
        self.dragon.health = 0

    def test_dead_dragon_deals_no_damage(self):
        self.assertEqual(self.dragon.deal_damage(), 0)

    def test_dead_dragon_takes_no_damage(self):
        self.dragon.take_damage(10)
        self.assertEqual(self.dragon.health, 0)

    def test_dead_dragon_does_not_move(self):
        self.dragon.move_left(10)
        self.dragon.move_right(10)
        self.dragon.move_up(10)
        self.dragon.move_down(10)
        self.dragon.move_forward(10)
        self.dragon.move_backward(10)
        self.assertEqual(self.dragon.get_position(), "(50, 100, 0)")

    def test_alive_dragon_still_acts(self):
        self.dragon.health = 10
        self.dragon.move_left(10)
        self.dragon.take_damage(4)
        self.assertEqual(self.dragon.get_position(), "(40, 100, 0)")
        self.assertEqual(self.dragon.health, 6)
        self.assertGreater(self.dragon.deal_damage(), 0)

    @given(distance=st.integers(min_value=0, max_value=100))
    def test_dead_dragon_position_is_invariant(self, distance: int):
        self.dragon.move_right(distance)
        self.dragon.move_down(distance)
        self.assertEqual(self.dragon.get_position(), "(50, 100, 0)")
