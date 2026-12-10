# 0009: Coverage.py

## Status

Accepted

## Context

The project needs to measure how much of the application package is exercised
by its unit tests.

## Decision

Use Coverage.py to run the unit-test suite with measurement enabled and
report coverage for the `src` package. Declare it as a development dependency
and expose it through the project's coverage launcher.

```pycon
>>> from bin.test_coverage import main
>>>
>>>
>>> callable(main)
True
```

## Consequences

Coverage reports use the `src` package as their measurement scope. Coverage
results are a diagnostic measure and do not replace behavioral assertions.
