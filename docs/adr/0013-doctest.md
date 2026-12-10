# 0013: doctest

## Status

Accepted

## Context

Examples in source documentation should remain executable, and Markdown
usage examples should be checked without duplicating unit-test assertions.

## Decision

Use Python's standard-library `doctest` for examples in production
docstrings. The project test runner also extracts and runs `pycon` examples
from the README and Markdown files under `docs/`.

```pycon
>>> import doctest
>>> from src.dragon import Dragon
>>>
>>>
>>> result = doctest.testmod()
>>> result.failed
0
```

## Consequences

Documented examples are checked by the regular test workflow. Examples must
be deterministic and show the expected output exactly.
