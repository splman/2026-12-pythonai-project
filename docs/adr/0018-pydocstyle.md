# 0018: pydocstyle

## Status

Accepted

## Context

Production-code docstrings need a consistent, automatically checked
convention.

## Decision

Use pydocstyle with its PEP 257 convention to check docstrings in production
Python modules. Declare it as a development dependency and run it through
the repository's documentation-check launcher.

```pycon
>>> from bin.test_documentation import main
>>>
>>>
>>> callable(main)
True
```

## Consequences

Docstring style can be verified independently from functional tests. The
check complements doctests, which verify that examples execute correctly.
