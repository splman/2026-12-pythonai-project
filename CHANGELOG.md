# Changelog

## Unreleased

- Added Python package metadata, setuptools configuration, and a `dev` extra
  to `pyproject.toml`.
- Added a manually triggered GitHub Actions workflow for the test suites.
- Added Behave and Hypothesis to development dependencies.
- Added `main.py` to create and display the Wawelski dragon.
- Updated the main demo to show the dragon moving from `(0, 0)` to `(1, 1)`.
- Added Pylint configuration, development dependency, and standalone launcher.
- Composed dragons with a position object while preserving coordinate access.
- Added retrieval of a dragon's current position as a formatted tuple string.
- Added default and custom initial dragon positions.
- Added random initial dragon health between 50 and 100, inclusive.
- Added the `Dragon` model with a name.
- Added validation requiring a dragon name.
- Added unittest, doctest, Behave BDD, and Hypothesis property tests.
- Added executable demo and test runner scripts in `bin`.
