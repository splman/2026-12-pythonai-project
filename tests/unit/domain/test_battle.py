# pylint: disable=missing-module-docstring,missing-class-docstring
# pylint: disable=missing-function-docstring
import unittest
from unittest.mock import patch

from hypothesis import given, strategies as st

from src.battle import fight
from src.dragon import Dragon
from src.hero import Hero


class BattleTestCase(unittest.TestCase):
    def test_dragon_strikes_first(self):
        dragon = Dragon("Wawelski")
        hero = Hero("Alice")
        dragon.health, hero.health = 10, 10
        with patch.object(dragon, "deal_damage", return_value=10):
            with patch.object(hero, "deal_damage", return_value=10):
                winner = fight(dragon, hero)
        self.assertEqual((dragon, 10), (winner, dragon.health))

    def test_hero_wins_when_dragon_dies_second(self):
        dragon = Dragon("Wawelski")
        hero = Hero("Alice")
        dragon.health, hero.health = 10, 15
        with patch.object(dragon, "deal_damage", return_value=5):
            with patch.object(hero, "deal_damage", return_value=5):
                winner = fight(dragon, hero)
        self.assertEqual((hero, 5), (winner, hero.health))

    @given(st.integers(min_value=1, max_value=100))
    def test_fight_ends_with_exactly_one_dead(self, _: int):
        dragon = Dragon("Wawelski")
        hero = Hero("Alice")
        winner = fight(dragon, hero)
        self.assertNotEqual(dragon.is_dead, hero.is_dead)
        self.assertFalse(winner.is_dead)
