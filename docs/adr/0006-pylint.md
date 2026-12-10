# 0006: Pylint

## Status

Accepted

## Context

The project needs a repeatable Python static-analysis tool that can be run
independently of its unit, documentation, and behavior tests.

## Decision

Use Pylint for Python static analysis. Declare it as a development dependency,
configure its maximum line length in `pyproject.toml`, and provide a
standalone launcher. The launcher uses the project virtual environment and
returns Pylint's exit status.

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
