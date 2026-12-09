# pylint: disable=missing-module-docstring,missing-function-docstring
# pylint: disable=missing-class-docstring

import unittest
from unittest.mock import patch
from hypothesis import given, strategies as st

from bin import run_pylint


class RunPylintPropertyTestCase(unittest.TestCase):

    @given(status=st.integers(min_value=0, max_value=255))
    def test_exit_status_is_preserved(self, status: int):
        with patch("bin.run_pylint.subprocess.run") as run:
            run.return_value.returncode = status
            self.assertEqual(run_pylint.main(), status)
