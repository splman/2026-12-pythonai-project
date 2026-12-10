# pylint: disable=missing-module-docstring,missing-class-docstring
# pylint: disable=missing-function-docstring
import unittest

from hypothesis import given, strategies as st

from src.dragon import Dragon


class DragonDeathTestCase(unittest.TestCase):
    def test_dragon_is_dead_when_health_is_zero(self):
        dragon = Dragon("Wawelski")
        dragon.health = 0
        self.assertTrue(dragon.is_dead)

    def test_dragon_is_dead_when_health_is_negative(self):
        dragon = Dragon("Wawelski")
        dragon.health = -1
        self.assertTrue(dragon.is_dead)

    @given(health=st.integers(max_value=0))
    def test_nonpositive_health_means_dragon_is_dead(self, health: int):
        dragon = Dragon("Wawelski")
        dragon.health = health
        self.assertTrue(dragon.is_dead)

    @given(health=st.integers(min_value=1))
    def test_positive_health_means_dragon_is_alive(self, health: int):
        dragon = Dragon("Wawelski")
        dragon.health = health
        self.assertFalse(dragon.is_dead)
