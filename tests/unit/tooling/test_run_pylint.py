# pylint: disable=missing-module-docstring,missing-function-docstring
# pylint: disable=missing-class-docstring

import sys
import unittest
from pathlib import Path
from unittest.mock import MagicMock, patch

from bin import run_pylint


class RunPylintTestCase(unittest.TestCase):

    @patch("bin.run_pylint.subprocess.run")
    def test_runs_pylint_and_propagates_exit_status(
        self, run_mock: MagicMock
    ):
        run_mock.return_value.returncode = 8
        self.assertEqual(run_pylint.main(), 8)
        run_mock.assert_called_once_with(
            [
                sys.executable,
                "-m",
                "pylint",
                "src",
                "bin",
                "tests",
                str(Path("features") / "steps"),
            ],
            cwd=run_pylint.ROOT_DIRECTORY,
            check=False,
        )

    @patch("bin.run_pylint.subprocess.run")
    def test_successful_run_returns_zero(self, run_mock: MagicMock):
        run_mock.return_value.returncode = 0
        self.assertEqual(run_pylint.main(), 0)
