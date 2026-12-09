"""Tests for the Pylint launcher."""

import sys
import unittest
from pathlib import Path
from unittest.mock import MagicMock, patch

from bin import run_pylint


class RunPylintTestCase(unittest.TestCase):
    """Verify invocation and exit status of the Pylint launcher.

    Example:
        >>> callable(run_pylint.main)
        True
    """

    @patch("bin.run_pylint.subprocess.run")
    def test_runs_pylint_and_propagates_exit_status(
        self, run_mock: MagicMock
    ) -> None:
        """Use the current Python and preserve a failing Pylint status.

        Example:
            >>> from unittest.mock import patch
            >>> with patch("bin.run_pylint.subprocess.run") as run:
            ...     run.return_value.returncode = 8
            ...     run_pylint.main()
            8
        """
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
    def test_successful_run_returns_zero(self, run_mock: MagicMock) -> None:
        """Return success when Pylint exits successfully.

        Example:
            >>> from unittest.mock import patch
            >>> with patch("bin.run_pylint.subprocess.run") as run:
            ...     run.return_value.returncode = 0
            ...     run_pylint.main()
            0
        """
        run_mock.return_value.returncode = 0
        self.assertEqual(run_pylint.main(), 0)
