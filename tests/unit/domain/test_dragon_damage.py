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
        with patch(
            "src.dragon.random.randint", side_effect=[75, damage]
        ):
            dragon = Dragon("Wawelski")
            result = dragon.deal_damage()
        self.assertEqual(result, damage)
