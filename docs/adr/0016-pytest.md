# 0016: pytest

## Status

Rejected

## Context

The project needed a unit-test framework and could either add an external
framework or use the test runner included with Python.

## Decision

Do not adopt pytest. Use the standard-library `unittest` framework, which
provides discovery, assertions, fixtures, and mocks without adding another
unit-test framework dependency. Use third-party tools only for testing needs
not covered by the standard library, such as property-based testing and BDD.

## Consequences

Unit tests use `unittest.TestCase` and the standard-library discovery
command. Pytest-specific fixtures and plugins are not part of the supported
test workflow.
