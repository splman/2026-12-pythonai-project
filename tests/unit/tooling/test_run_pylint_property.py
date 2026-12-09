"""Property tests for the Pylint launcher."""

import unittest
from unittest.mock import patch

from hypothesis import given, strategies as st

from bin import run_pylint


class RunPylintPropertyTestCase(unittest.TestCase):
    """Verify that Pylint exit statuses are propagated unchanged.

    Example:
        >>> callable(run_pylint.main)
        True
    """

    @given(status=st.integers(min_value=0, max_value=255))
    def test_exit_status_is_preserved(self, status: int) -> None:
        """Return Pylint's exit status without modifying it.

        Example:
            >>> from unittest.mock import patch
            >>> with patch("bin.run_pylint.subprocess.run") as run:
            ...     run.return_value.returncode = 0
            ...     run_pylint.main()
            0
        """
        with patch("bin.run_pylint.subprocess.run") as run:
            run.return_value.returncode = status
            self.assertEqual(run_pylint.main(), status)
