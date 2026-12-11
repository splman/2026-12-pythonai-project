# pylint: disable=missing-module-docstring,missing-class-docstring
# pylint: disable=missing-function-docstring
import unittest
from unittest.mock import patch

from hypothesis import given, strategies as st

from src.hero import Hero
from src.position import Position


class HeroCreationTestCase(unittest.TestCase):
    def test_hero_has_name_and_default_class(self):
        hero = Hero("Alice")
        self.assertEqual(
            ("Alice", "Warrior"), (hero.name, hero.character_class)
        )

    def test_hero_without_name_raises_error(self):
        with self.assertRaisesRegex(ValueError, "Hero name is required"):
            Hero()

    def test_hero_with_blank_name_raises_error(self):
        with self.assertRaises(ValueError):
            Hero("  ")

    def test_hero_starts_at_origin(self):
        self.assertEqual("(0, 0, 0)", Hero("Alice").get_position())

    @given(st.integers())
    def test_health_is_within_range(self, _: int):
        self.assertTrue(25 <= Hero("Alice").health <= 75)


class HeroMovementTestCase(unittest.TestCase):
    def test_set_position(self):
        hero = Hero("Alice")
        hero.set_position(10, 20)
        self.assertEqual("(10, 20, 0)", hero.get_position())

    def test_moves_sequence(self):
        hero = Hero("Alice", Position(10, 20))
        hero.move_left(10)
        hero.move_down(20)
        hero.move_left(10)
        hero.move_right(15)
        hero.move_right(15)
        hero.move_up(5)
        hero.move_down(5)
        self.assertEqual("(30, 40, 0)", hero.get_position())


class HeroDamageTestCase(unittest.TestCase):
    @given(st.integers())
    def test_damage_is_within_range(self, _: int):
        self.assertTrue(1 <= Hero("Alice").deal_damage() <= 12)

    def test_take_damage_rejects_negative(self):
        with self.assertRaises(ValueError):
            Hero("Alice").take_damage(-1)

    @given(st.integers(min_value=0, max_value=1000))
    def test_health_never_below_zero(self, damage: int):
        hero = Hero("Alice")
        hero.take_damage(damage)
        self.assertGreaterEqual(hero.health, 0)

    def test_texture_follows_life_state(self):
        hero = Hero("Alice")
        alive = hero.texture
        hero.take_damage(1000)
        self.assertEqual(
            ("img/alice/alive.png", "img/alice/dead.png"),
            (alive, hero.texture),
        )


class HeroDeathTestCase(unittest.TestCase):
    def test_death_drops_all_gold_and_remembers_position(self):
        hero = Hero("Alice", Position(3, 4))
        hero.gold = 40
        hero.take_damage(1000)
        self.assertEqual(
            (0, 40, "(3, 4, 0)"),
            (hero.gold, hero.dropped_gold, hero.last_position),
        )

    def test_death_happens_only_once(self):
        hero = Hero("Alice")
        hero.gold = 40
        hero.take_damage(1000)
        hero.gold = 5
        hero.take_damage(1)
        self.assertEqual(5, hero.gold)

    def test_death_message_shows_last_position(self):
        hero = Hero("Alice", Position(1, 2))
        self.assertEqual(
            "Hero Alice died at (1, 2, 0), 0 gold dropped", hero.die()
        )

    def test_hero_alive_with_positive_health(self):
        with patch("src.hero.random.randint", return_value=25):
            self.assertFalse(Hero("Alice").is_dead)
