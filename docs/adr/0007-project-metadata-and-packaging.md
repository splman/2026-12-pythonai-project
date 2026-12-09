# 0007: Project metadata and packaging

## Status

Accepted

## Context

The project previously used `pyproject.toml` only for Pylint configuration.
That left package metadata, the supported Python version, and development
dependencies without a single project-level definition.

## Decision

Use setuptools as the PEP 517 build backend. Declare the `dragon-project`
package metadata and Python 3.10 minimum in `pyproject.toml`, and define
development tools in the `dev` optional dependency group. Keep
`requirements-dev.txt` as a convenient entry point that installs this group.
This ADR records the original decision; the current supported Python version
is defined by `.python-version` and `requires-python` in `pyproject.toml`.

```pycon
>>> from pathlib import Path
>>>
>>>
>>> Path("pyproject.toml").is_file()
True
```

## Consequences

Project metadata and development dependencies have one source of truth.
Building the package requires setuptools, and developer/test setup should use
the `dev` extra or `requirements-dev.txt`.
