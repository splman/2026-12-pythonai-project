---
applyTo: "**/*.py"
---

## Python

- Ensure `.python-version` exists and is not empty. Use its Python version
  (currently 3.15) and keep it compatible with `requires-python` in
  `pyproject.toml`.
- Put application code in `src/` and tests in `tests/`.
- Follow PEP 8, use `snake_case` for variables and functions, and
  `PascalCase` for classes.
- Annotate function and method parameters and return values, and class
  attributes where appropriate; follow test-specific rules in
  `unittest.instructions.md`.
- Raise exceptions for errors and use the `logging` module for diagnostics;
  do not use `print` for either.
- Order imports as standard library, third-party, then project imports.
  Do not add a blank line between standard-library and third-party imports.
- Do not install packages unless instructed, except for the development
  tools permitted by `AGENTS.md`. Update `pyproject.toml` and
  `requirements-dev.txt` for each new library, and ignore generated temporary
  files it creates.
- Run the repository's Pylint launcher (`bin/run_pylint.bat`) and maintain a
  code-quality score of at least 9.0.
- Follow `docstring.instructions.md` for production-code docstrings.
