# AGENTS.md

## Technology

- Always use the latest version of the agent.
- Always use the latest version of the Python and external libraries.

## Modules

- Do not install any packages unless instructed otherwise (except: `behave`, `hypothesis`, `black`, `ruff`, `bandit`, itp.)

## Code

- Use PEP-8 for code style and PEP-257 for docstrings.
- Always create docstrings with examples for all functions and classes.
- Always generate type annotations for all functions and classes.

## Documentation

- Always create and update documentation in Markdown with `pycon` code fences for each functionality.
- When introducing new concept, technology or library always create ADR (Architecture Decision Record) in `docs/adr` folder.
- Always create and update `CHANGELOG.md` for each functionality.
- Always create and update `README.md` for usage instructions.


## Tests

- Use `unittest` for unit testing (do not use `pytest`).
- Use `doctest` for doc testing.
- Use `behave` for BDD testing.
- Use `hypothesis` for property-based testing.
- Each functionality MUST have tests: unit, doc, bdd and property-based.
- Each new functionality should have dedicated `TestCase` class in unit tests.
- Doctests should not copy unit tests, but demonstrate usage of the functionality.
- All tests MUST always pass before committing code.