# 0010: Testing strategy

## Status

Accepted

## Context

The project needs fast unit tests, executable usage documentation, readable
behavior scenarios, and checks for invariants across a range of input values.
The test tools should fit together without making the unit-test runner itself
an additional project dependency.

## Decision

Use the standard-library `unittest` framework instead of `pytest`. It provides
test discovery, fixtures, mocks, and assertions without adding another
dependency. Hypothesis integrates with `unittest.TestCase` and supplies
generated examples where checking an invariant is more useful than repeating
individual fixed cases.

Use doctests for short, executable examples in source docstrings and Markdown.
Use Behave for user-facing Given/When/Then scenarios that describe observable
behavior independently from the implementation-level unit tests. Keep unit
tests organized by behavior in `tests/unit/domain/` and Behave features in
`features/`, with feature-specific step definitions in `features/steps/`.
Expected validation exceptions are captured by their Behave steps and
asserted for type and message, rather than treated as unexpected tracebacks.

```pycon
>>> import unittest
>>> from src.dragon import Dragon
>>>
>>>
>>> test = unittest.TestCase()
>>> test.assertEqual(Dragon("Wawelski").name, "Wawelski")
```

## Consequences

The standard-library runner can run all unit tests and doctests without
installing a separate unit-test framework. Doctests keep documented examples
executable, Behave scenarios express user-visible requirements, and
Hypothesis tests exercise invariants over generated valid inputs. These test
types are complementary; each is used only where it provides meaningful
coverage.
