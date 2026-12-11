# pylint: disable=missing-module-docstring,missing-class-docstring
# pylint: disable=missing-function-docstring
import unittest

from hypothesis import given, strategies as st

from src.dragon import Dragon


class DragonStatusTestCase(unittest.TestCase):
    def test_boundaries_map_to_statuses(self):
        expected = {
            100: "Full Health",
            99: "Injured",
            75: "Injured",
            74: "Badly Wounded",
            25: "Badly Wounded",
            24: "Near Death",
            1: "Near Death",
            0: "Dead",
            -1: "Dead",
        }
        dragon = Dragon("Wawelski")
        for health, status in expected.items():
            dragon.health = health
            self.assertEqual(status, dragon.status, health)

    @given(health=st.integers(min_value=75, max_value=99))
    def test_injured_range(self, health: int):
        dragon = Dragon("Wawelski")
        dragon.health = health
        self.assertEqual("Injured", dragon.status)

    @given(health=st.integers(min_value=25, max_value=74))
    def test_badly_wounded_range(self, health: int):
        dragon = Dragon("Wawelski")
        dragon.health = health
        self.assertEqual("Badly Wounded", dragon.status)

    @given(health=st.integers(min_value=1, max_value=24))
    def test_near_death_range(self, health: int):
        dragon = Dragon("Wawelski")
        dragon.health = health
        self.assertEqual("Near Death", dragon.status)

    @given(health=st.integers(max_value=0))
    def test_nonpositive_health_is_dead(self, health: int):
        dragon = Dragon("Wawelski")
        dragon.health = health
        self.assertEqual("Dead", dragon.status)
