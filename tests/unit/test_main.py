# pylint: disable=missing-module-docstring,missing-function-docstring
# pylint: disable=missing-class-docstring
import unittest
from contextlib import redirect_stdout
from io import StringIO
from unittest.mock import patch

from hypothesis import given, strategies as st

from src.dragon import Dragon
from src.main import display_death_message, main


class MainTestCase(unittest.TestCase):
    def test_demo_prints_expected_dragon_and_positions(self):
        output = StringIO()
        with (
            patch("src.dragon.random.randint", side_effect=[75, 12, 42]),
            redirect_stdout(output),
        ):
            status = main()
        self.assertEqual(status, 0)
        self.assertEqual(
            output.getvalue(),
            "Wawelski\nMissing-name example: Dragon name is required\n"
            "(50, 100, 0)\n(10, 20, 0)\n(0, 40, 0)\n"
            "(15, 40, 0)\n(30, 35, 0)\n(30, 40, 0)\n"
            "Flight: (30, 40, 10)\nDive: (30, 40, -5)\nDamage: 12\n"
            "Health after 10 damage: 65\n"
            "Is dead: False\n"
            "Health after 20 damage: 45\n"
            "Is dead: False\n"
            "Health after 30 damage: 15\n"
            "Is dead: False\n"
            "Health after 40 damage: 0\n"
            "Dragon Wawelski is dead\n"
            "42 gold dropped\n"
            "Is dead: True\n"
            "Health after 50 damage: 0\n"
            "Is dead: True\n",
        )


class DeathMessageTestCase(unittest.TestCase):
    @given(gold=st.integers(min_value=1, max_value=100))
    def test_dead_dragon_displays_gold_drop(self, gold: int):
        dragon = Dragon("Wawelski")
        dragon.health = 0
        output = StringIO()
        with (
            patch("src.main.random.randint", return_value=gold) as randint,
            redirect_stdout(output),
        ):
            display_death_message(dragon)
        self.assertEqual(
            output.getvalue(),
            f"Dragon Wawelski is dead\n{gold} gold dropped\n",
        )
        randint.assert_called_once_with(1, 100)

    def test_living_dragon_does_not_display_gold_drop(self):
        dragon = Dragon("Wawelski")
        output = StringIO()
        with (
            patch("src.main.random.randint") as randint,
            redirect_stdout(output),
        ):
            display_death_message(dragon)
        self.assertEqual(output.getvalue(), "")
        randint.assert_not_called()
