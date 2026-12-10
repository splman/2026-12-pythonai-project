# 0014: Behave

## Status

Accepted

## Context

The project needs readable scenarios that describe user-visible behavior
independently of implementation-level unit tests.

## Decision

Use Behave for behavior-driven development scenarios written in Given/When/
Then form. Keep feature files in `features/` and feature-specific steps in
`features/steps/`. Run the scenarios as part of the project test runner.

```pycon
>>> from pathlib import Path
>>>
>>>
>>> Path("features/dragon_health.feature").is_file()
True
```

## Consequences

Requirements can be expressed in domain language and executed against the
application. Step definitions should remain small and delegate behavior to
the application code.
