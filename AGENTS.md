# AGENTS.md

## Technology

- Always use the latest version of the agent.
- Always use the version of Python specified in `.python-version` file.
- Make sure that `.python-version` exists and it is not empty.
- Make sure that `.python-version` file is compatible with `pyproject.toml` file.

## Modules

- Do not install any packages unless instructed otherwise (except: `behave`, `hypothesis`, `black`, `ruff`, `bandit`, etc.).
- Update `requirements.txt` and `pyproject.toml` for each new library.
- Adding new modules add their temporary files to `.gitignore` (e.g., `.hypothesis/`, `.pylint/`, etc.).
- Importing modules should be done in the following order:
  1. Standard library imports
  2. Third-party imports
  3. Local application/library-specific imports
- Do not make empty line between standard library imports and third-party imports

## Code

- Keep code in the `src` folder.
- Use PEP-8 for code style and PEP-257 for docstrings.
- Create docstrings with examples for all functions and classes.
- Generate type annotations for all functions and classes.

## Documentation

- Create and update documentation in Markdown with `pycon` code fences for each functionality.
- For every new functionality, always update documentation in `docs/` and include usage examples in doctest (`pycon`) format.
- When introducing a new concept, technology, or library, create an ADR (Architecture Decision Record) in the `docs/adr` folder.
- Create and update `CHANGELOG.md` for each functionality.
- Create and update `README.md` for usage instructions.
- Use PEP-8 style in Markdown `pycon` code fences (separate imports with a blank line, 79 characters per line, etc.).
- In every `pycon` code fence, always keep two `>>>` lines of spacing between imports and the rest of the code.
- Exception: do not separate standard-library/system imports from project imports with a blank line.
- Consider each new feature as a new release and update `CHANGELOG.md` and `README.md` accordingly.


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
- Each functionality should have tests: unit, doc, bdd, and property-based.
- Each new functionality should have a dedicated `TestCase` class in unit tests.
- Doctests should not copy unit tests, but demonstrate usage.
- The `bin/test` script should run all test types: unit, doc, bdd, property-based, etc.
- When a new `bin/test-*` script is added, add it to GitHub Actions workflow matrix in `.github/workflows/push.yml`.
- Do not add docstring in TestCase classes and methods
- Do not add docstrings to unit test modules or unit test methods.
- Behave step functions and BDD step modules must not contain docstrings.
- In a single test body (unit, BDD, property, etc.) do not add blank lines.
- Do not add return type annotation to TestCase Methods (e.g., `def test_mymethod(self) -> None:`).
- Always add type annotations to TestCase Methods parameters (e.g., `def test_mymethod(self, a: str, b: int):`).


## Running

- Run the game with the `bin/run` script.
- Run tests with the `bin/test` script.

## Definition of Done (DoD)

- All tests should pass
- Code quality should be checked with `bin/test-lint` script.
- Code quality score cannot be lower than 9.0 (out of 10).