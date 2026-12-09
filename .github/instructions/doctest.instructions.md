---
applyTo: "src/**/*.py,bin/**/*.py,main.py,docs/**/*.md,README.md"
---

## Doctest

- Use doctests to demonstrate how users call functionality, not to copy
  assertions already covered by unit tests.
- Put examples in docstrings or named `pycon` Markdown fences and show the
  expected output exactly, including exception types and messages when
  documenting errors.
- Keep examples short, deterministic, and executable in the repository
  environment. Do not depend on unspecified random values or local state.
- Keep Python examples PEP 8 compliant and within 79 characters per line.
- Include doctests in the repository's test run.
