
# pylint: disable=missing-module-docstring,missing-class-docstring
# pylint: disable=missing-function-docstring
import doctest
import unittest
from hypothesis import given
from hypothesis import strategies as st

from src.dragon import Dragon
import src.dragon


class DragonTestCase(unittest.TestCase):

    def test_create_dragon_with_name(self):
        dragon = Dragon("Wawelski")
        self.assertIsInstance(dragon, Dragon)
        self.assertEqual(dragon.name, "Wawelski")

    def test_create_dragon_without_name_raises_error(self):
        with self.assertRaisesRegex(ValueError, "Dragon name is required"):
            Dragon()

    def test_create_dragon_with_blank_name_raises_error(self):
        with self.assertRaisesRegex(ValueError, "Dragon name is required"):
            Dragon("   ")

    @given(name=st.text().filter(lambda value: bool(value.strip())))
    def test_dragon_preserves_name(self, name: str):
        assert Dragon(name).name == name


def load_tests(
    loader: unittest.TestLoader,
    tests: unittest.TestSuite,
    pattern: str,
) -> unittest.TestSuite:
    """Add doctests to the unittest suite.

    :param loader: Unittest loader.
    :param tests: Existing tests.
    :param pattern: Filename pattern.
    :return: Complete test suite.

    Example:
        >>> suite = load_tests(unittest.TestLoader(), unittest.TestSuite(), "")
        >>> isinstance(suite, unittest.TestSuite)
        True
    """
    del loader, pattern

    tests.addTests(doctest.DocTestSuite(src.dragon))
    return tests


if __name__ == "__main__":
    unittest.main()
