# pylint: disable=missing-module-docstring,missing-function-docstring
# pylint: disable=missing-class-docstring
import unittest
from contextlib import redirect_stdout
from io import StringIO

from main import main


class MainTestCase(unittest.TestCase):
    def test_demo_prints_expected_dragon_and_positions(self):
        output = StringIO()
        with redirect_stdout(output):
            status = main()
        self.assertEqual(status, 0)
        self.assertEqual(output.getvalue(), "Wawelski\n(50, 100)\n(10, 20)\n")
