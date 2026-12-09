---
applyTo: "tests/unit/**/*.py"
---

## Unittest

- Use Python's `unittest`; do not use `pytest`.
- Create a dedicated `unittest.TestCase` class for each new functionality.
- Name test methods `test_*` and use `unittest` assertions to make failures
  informative.
- Keep each test body focused on one behavior and do not insert blank lines
  within a test body.
- Do not add docstrings to test modules, `TestCase` classes, or test methods.
- Annotate test method parameters, but do not add return annotations to
  `TestCase` methods.
- Keep unit tests in `tests/`; do not duplicate usage examples that belong in
  doctests.
- Cover each new behavior with unit, doctest, Behave, and property-based tests
  where each test type provides meaningful coverage.
- Run all test suites with `bin/run_tests.bat` on Windows or
  `python bin/run_tests.py` on other platforms.