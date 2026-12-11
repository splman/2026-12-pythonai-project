# Changelog

## Unreleased

- Added the `Hero` class ("Alice") and the turn-based `fight` between a
  dragon and a hero.
- A dead dragon can no longer deal damage (returns 0), take damage, or move.

- Added `Dragon.status`, returning `Full Health`, `Injured`, `Badly Wounded`,
  `Near Death`, or `Dead` based on health percentage.

- Added `Dragon.texture`, returning `img/dragon/alive.png` or
  `img/dragon/dead.png` depending on health.
- Demonstrate missing-name validation, flight, and diving in the Wawelski demo.
- Bound dragon positions to x 0..1920, y 0..1080, and z -100..100;
  add forward/backward depth movement and display all three coordinates.
- Preserve depth when calling `set_position(x, y)` without a z argument.
- Display a random gold drop from 1 to 100 when a dragon dies in the demo.
- Extract gold-drop generation into the `GoldDropGenerator` class.
- Display a named death message in the Wawelski demo when the dragon's health
  reaches zero.
- Added the `Dragon.is_dead` property for detecting zero or negative health
  and included the death state in the demo.
- Require project virtual environments for command-line scripts, add Bash
  launchers alongside Windows batch launchers, and document both workflows.
- Document the project's testing strategy and update the README title.
- Added launchers and development dependencies for coverage, Flake8,
  pydocstyle, Cosmic Ray mutation testing, and Ruff formatting.

- Added random dragon damage between 5 and 20 and included the complete
  movement and damage use case in the demo.

- Added dragon damage reception, reducing health without allowing it to fall
  below zero.

- Updated the demo to move Wawelski left by 10 and down by 20.

- Added directional dragon movement for right, left, up, and down distances.

- Aligned project instructions, test discovery, doctest coverage, and CI
  Python version with the repository's current configuration.
- Added Python package metadata, setuptools configuration, and a `dev` extra
  to `pyproject.toml`.
- Added a manually triggered GitHub Actions workflow for the test suites.
- Added an API for setting both dragon coordinates after creation.
- Changed dragon creation to accept a `Position` object as an argument.
- Updated the demo to initialize Wawelski at `(50, 100)` and move it to
  `(10, 20)`.
- Added Behave and Hypothesis to development dependencies.
- Added `src/main.py` to create and display the Wawelski dragon.
- Added Pylint configuration, development dependency, and standalone launcher.
- Composed dragons with a position object while preserving coordinate access.
- Added retrieval of a dragon's current position as a formatted tuple string.
- Added default and custom initial dragon positions.
- Added random initial dragon health between 50 and 100, inclusive.
- Added the `Dragon` model with a name.
- Added validation requiring a dragon name.
- Added unittest, doctest, Behave BDD, and Hypothesis property tests.
- Added executable demo and test runner scripts in `bin`.
