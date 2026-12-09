---
applyTo: "src/**/*.py,bin/**/*.py,main.py"
---

## Docstrings

- Follow PEP 257 for production-code module, class, and function docstrings.
- Document every production class and function with a concise purpose and a
  runnable usage example.
- Describe parameters, return values, and raised exceptions when useful to
  understand the public behavior.
- Keep examples accurate, deterministic, and suitable for doctest execution.
- Do not add docstrings to unit-test modules, `TestCase` classes or methods,
  or Behave step modules or functions; follow their specific instructions.
