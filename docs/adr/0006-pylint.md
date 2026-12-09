# 0006: Pylint static analysis

## Status

Accepted

## Context

The project needs a repeatable static analysis command independent of its
unit, documentation, and behavior tests.

## Decision

Declare Pylint as a development dependency, configure its maximum line length
in `pyproject.toml`, and provide a standalone launcher. The launcher uses the
active Python interpreter and returns Pylint's exit status.

```pycon
>>> from bin.run_pylint import main
>>>
>>>
>>> callable(main)
True
```

## Consequences

Pylint must be installed before running the launcher. It checks application
code, scripts, tests, and Behave steps; it does not replace the test suites.
