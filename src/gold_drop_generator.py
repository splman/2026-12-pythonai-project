"""Generate random gold-drop amounts."""

import random
from collections.abc import Callable


class GoldDropGenerator:
    """Generate an amount of dropped gold between 1 and 100.

    :param randint: Optional random integer function for controlled generation.

    Example:
        >>> from unittest.mock import patch
        >>> with patch(
        ...     "src.gold_drop_generator.random.randint", return_value=25
        ... ):
        ...     GoldDropGenerator().generate()
        25
    """

    def __init__(
        self,
        randint: Callable[[int, int], int] | None = None,
    ) -> None:
        """Initialize the generator with an optional random source.

        :param randint: Function that returns an integer for inclusive bounds.

        Example:
            >>> GoldDropGenerator(lambda minimum, maximum: maximum).generate()
            100
        """
        self._randint = randint if randint is not None else random.randint

    def generate(self) -> int:
        """Return a random gold amount from 1 through 100.

        Example:
            >>> GoldDropGenerator(lambda minimum, maximum: minimum).generate()
            1
        """
        return self._randint(1, 100)
