# pylint: disable=missing-module-docstring,missing-function-docstring
# pylint: disable=missing-class-docstring
import unittest
from unittest.mock import call, patch

from hypothesis import given
from hypothesis import strategies as st

from src.dragon import Dragon


class DragonDamageTestCase(unittest.TestCase):
    def test_dragon_deals_random_damage_in_range(self):
        with patch(
            "src.dragon.random.randint", side_effect=[75, 12]
        ) as randint:
            dragon = Dragon("Wawelski")
            damage = dragon.deal_damage()
        self.assertEqual(damage, 12)
        self.assertEqual(
            randint.call_args_list,
            [call(50, 100), call(5, 20)],
        )

    @given(damage=st.integers(min_value=5, max_value=20))
    def test_damage_value_is_returned(self, damage: int):
        with patch("src.dragon.random.randint", side_effect=[75, damage]):
            dragon = Dragon("Wawelski")
            result = dragon.deal_damage()
        self.assertEqual(result, damage)


class DragonTakeDamageTestCase(unittest.TestCase):
    def test_taking_damage_reduces_health(self):
        with patch("src.dragon.random.randint", return_value=50):
            dragon = Dragon("Wawelski")
        dragon.take_damage(10)
        self.assertEqual(dragon.health, 40)

    def test_taking_damage_does_not_reduce_health_below_zero(self):
        with patch("src.dragon.random.randint", return_value=50):
            dragon = Dragon("Wawelski")
        dragon.take_damage(60)
        self.assertEqual(dragon.health, 0)

    def test_negative_damage_raises_value_error(self):
        with patch("src.dragon.random.randint", return_value=50):
            dragon = Dragon("Wawelski")
        with self.assertRaisesRegex(ValueError, "Damage cannot be negative"):
            dragon.take_damage(-1)

    @given(damage=st.integers(min_value=0, max_value=200))
    def test_health_never_becomes_negative(self, damage: int):
        with patch("src.dragon.random.randint", return_value=50):
            dragon = Dragon("Wawelski")
        dragon.take_damage(damage)
        self.assertGreaterEqual(dragon.health, 0)
