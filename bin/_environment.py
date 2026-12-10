"""Helpers for validating the command-line environment."""

import logging
import sys


LOGGER = logging.getLogger(__name__)


def require_virtual_environment() -> None:
    """Exit with an error when the active interpreter is not in a venv.

    Example:
        >>> callable(require_virtual_environment)
        True
    """
    if sys.prefix == sys.base_prefix:
        LOGGER.error(
            "A project virtual environment is required. "
            "Create .venv and install the project dependencies."
        )
        raise SystemExit(1)
