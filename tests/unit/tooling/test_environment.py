# pylint: disable=missing-module-docstring,missing-function-docstring
# pylint: disable=missing-class-docstring
import unittest
from unittest.mock import patch

from bin._environment import require_virtual_environment


class VirtualEnvironmentTestCase(unittest.TestCase):
    def test_virtual_environment_is_accepted(self):
        with (
            patch("bin._environment.sys.prefix", "/project/.venv"),
            patch("bin._environment.sys.base_prefix", "/python"),
        ):
            require_virtual_environment()

    def test_system_interpreter_is_rejected(self):
        with (
            patch("bin._environment.sys.prefix", "/python"),
            patch("bin._environment.sys.base_prefix", "/python"),
            self.assertLogs("bin._environment", level="ERROR"),
        ):
            with self.assertRaises(SystemExit) as error:
                require_virtual_environment()
        self.assertEqual(error.exception.code, 1)
