# pylint: disable=missing-module-docstring,missing-function-docstring
# pylint: disable=missing-class-docstring

import unittest
from unittest.mock import patch
from hypothesis import given, strategies as st

from src.dragon import Dragon


class DragonHealthTestCase(unittest.TestCase):

    def test_health_is_generated_for_each_dragon(self):
        with patch(
            "src.dragon.random.randint", side_effect=[50, 100]
        ) as randint:
            first = Dragon("Wawelski")
            second = Dragon("Wawelski")
        self.assertEqual(first.health, 50)
        self.assertEqual(second.health, 100)
        self.assertEqual(randint.call_count, 2)
        randint.assert_called_with(50, 100)

    @given(name=st.text(min_size=1).filter(lambda value: bool(value.strip())))
    def test_health_is_an_integer_in_range(self, name: str):
        dragon = Dragon(name)
        self.assertIsInstance(dragon.health, int)
        self.assertGreaterEqual(dragon.health, 50)
        self.assertLessEqual(dragon.health, 100)

    @given(health=st.integers(min_value=50, max_value=100))
    def test_generated_health_is_preserved(self, health: int):
        with patch("src.dragon.random.randint", return_value=health):
            dragon = Dragon("Wawelski")
        self.assertEqual(dragon.health, health)
