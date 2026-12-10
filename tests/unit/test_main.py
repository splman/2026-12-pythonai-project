# pylint: disable=missing-module-docstring,missing-function-docstring
# pylint: disable=missing-class-docstring
import unittest
from contextlib import redirect_stdout
from io import StringIO
from unittest.mock import patch

from src.main import main


class MainTestCase(unittest.TestCase):
    def test_demo_prints_expected_dragon_and_positions(self):
        output = StringIO()
        with (
            patch("src.dragon.random.randint", side_effect=[75, 12]),
            redirect_stdout(output),
        ):
            status = main()
        self.assertEqual(status, 0)
        self.assertEqual(
            output.getvalue(),
            "Wawelski\n(50, 100)\n(10, 20)\n(0, 40)\n"
            "(5, 40)\n(20, 35)\n(20, 40)\nDamage: 12\n"
            "Health after 10 damage: 65\n"
            "Is dead: False\n"
            "Health after 20 damage: 45\n"
            "Is dead: False\n"
            "Health after 30 damage: 15\n"
            "Is dead: False\n"
            "Health after 40 damage: 0\n"
            "Dragon Wawelski is dead\n"
            "Is dead: True\n"
            "Health after 50 damage: 0\n"
            "Is dead: True\n",
        )
