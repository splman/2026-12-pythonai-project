# 0010: unittest

## Status

Accepted

## Context

The project needs a maintainable unit-test framework for implementation-level
checks, with test discovery, assertions, fixtures, and mocking.

## Decision

Use Python's standard-library `unittest` framework for unit tests. Organize
tests by behavior under `tests/`, and run them with unittest discovery.
Hypothesis tests can inherit from `unittest.TestCase` and generate cases for
invariants.

```pycon
>>> import unittest
>>> from unittest import TestCase
>>> from src.dragon import Dragon
>>>
>>>
>>> test = TestCase()
>>> test.assertEqual(Dragon("Wawelski").name, "Wawelski")
```

## Consequences

Unit tests do not require a separate third-party test framework. This keeps
the unit-test runner lightweight while allowing tests to use standard
assertions, discovery, and mocks.
