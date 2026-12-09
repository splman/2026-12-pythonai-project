# AGENTS.md

## Technology

- Always use the latest version of the agent.
- Always use the version of Python specified in `.python-version` file.
- Make sure that `.python-version` exists and it is not empty.
- Make sure that `.python-version` is compatible with `pyproject.toml`.

## Modules

- Do not install packages unless instructed otherwise (except for tools such as
  `behave`, `hypothesis`, `black`, `ruff`, and `bandit`).
- Update `requirements-dev.txt` (or the applicable requirements manifest) and
  `pyproject.toml` for each new library.
- Add temporary files created by new modules to `.gitignore` (for example,
  `.hypothesis/` and `.pylint/`).
- Importing modules should be done in the following order:
  1. Standard library imports
  2. Third-party imports
  3. Local application/library-specific imports
- Do not leave a blank line between standard-library and third-party imports.

## Code

- Keep code in the `src` folder.
- Use PEP-8 for code style and PEP-257 for docstrings.
- Create docstrings with examples for all functions and classes.
- Generate type annotations for all functions and classes.

## Documentation

- Create and update Markdown documentation with `pycon` code fences for each
  functionality.
- For each new functionality, update `docs/` and include usage examples in
  doctest (`pycon`) format.
- When introducing a concept, technology, or library, create an Architecture
  Decision Record (ADR) in `docs/adr/`.
- Create and update `CHANGELOG.md` for each functionality.
- Create and update `README.md` for usage instructions.
- Use PEP 8 style in Markdown `pycon` fences: separate imports with a blank
  line, and keep lines within 79 characters.
- In every `pycon` fence, keep two `>>>` lines of spacing between imports and
  the rest of the code.
- Exception: do not separate standard-library/system imports from project
  imports with a blank line.
- Treat each new feature as a release and update `CHANGELOG.md` and
  `README.md` accordingly.


## Tests

- Keep tests in the `tests` folder.
- Use `unittest` for unit testing (do not use `pytest`).
- Use `doctest` for doc testing.
- Use `behave` for BDD testing.
- Behave step functions must not have docstrings.
- Split Behave step definitions into separate files matching features.
  - Keep shared Given/When/Then steps in a feature-specific common step file.
  - Put feature-specific steps in separate `*_steps.py` files.
- Use `hypothesis` for property-based testing.
- Cover each behavior with unit, documentation, BDD, and property-based tests
  where each test type provides meaningful coverage.
- Give each new functionality a dedicated `TestCase` class in unit tests.
- Doctests should not copy unit tests, but demonstrate usage.
- The `bin/run_tests.py` script should run all test types: unit, doc, BDD,
  property-based, etc.
- Ensure `.github/workflows/tests.yml` runs the project test runner in CI.
- Do not add docstring in TestCase classes and methods
- Do not add docstrings to unit test modules or unit test methods.
- Behave step functions and BDD step modules must not contain docstrings.
- In a single test body (unit, BDD, property, etc.) do not add blank lines.
- Do not add return annotations to `TestCase` methods (for example,
  `def test_method(self) -> None:`).
- Annotate `TestCase` method parameters (for example,
  `def test_method(self, value: str):`).


## Running

- Run the game with `bin/run_demo.bat` on Windows or
  `python bin/run_demo.py` on other platforms.
- Run tests with `bin/run_tests.bat` on Windows or
  `python bin/run_tests.py` on other platforms.

## Definition of Done (DoD)

- All tests should pass
- Code quality should be checked with `bin/run_pylint.bat` on Windows or
  `python bin/run_pylint.py` on other platforms.
- Code quality score cannot be lower than 9.0 (out of 10).