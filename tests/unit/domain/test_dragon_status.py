# pylint: disable=missing-module-docstring,missing-class-docstring
# pylint: disable=missing-function-docstring
import unittest

from hypothesis import given, strategies as st

from src.dragon import Dragon


class DragonStatusTestCase(unittest.TestCase):
    def test_status_at_each_boundary(self):
        expected = {
            100: "Full Health",
            99: "Injured",
            75: "Injured",
            74: "Badly Wounded",
            25: "Badly Wounded",
            24: "Near Death",
            1: "Near Death",
            0: "Dead",
            -5: "Dead",
        }
        dragon = Dragon("Wawelski")
        for health, status in expected.items():
            dragon.health = health
            self.assertEqual(status, dragon.status, health)

    @given(health=st.integers(min_value=1, max_value=24))
    def test_low_health_means_near_death(self, health: int):
        dragon = Dragon("Wawelski")
        dragon.health = health
        self.assertEqual("Near Death", dragon.status)

    @given(health=st.integers(max_value=0))
    def test_nonpositive_health_means_dead(self, health: int):
        dragon = Dragon("Wawelski")
        dragon.health = health
        self.assertEqual("Dead", dragon.status)
