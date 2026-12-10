# 0015: Hypothesis

## Status

Accepted

## Context

Some domain invariants should hold across many valid inputs rather than only
for a small set of manually selected examples.

## Decision

Use Hypothesis for property-based tests. Define valid input domains with
strategies and use `@given` to check general invariants. Hypothesis is used
with the project's `unittest` test cases.

```pycon
>>> from hypothesis import given, strategies as st
>>> import unittest
>>>
>>>
>>> callable(given) and callable(st.integers) and callable(unittest.TestCase)
True
```

## Consequences

Generated test cases can expose edge cases and shrink failures to simpler
examples. Strategies should describe the valid input domain directly.
