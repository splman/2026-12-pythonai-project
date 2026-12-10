# 0007: Setuptools packaging

## Status

Accepted

## Context

The application needs standard Python project metadata and a build backend
so it can be installed and its development tools can be declared consistently.

## Decision

Use setuptools as the PEP 517 build backend. Declare the `dragon-project`
metadata, supported Python version, and `src` package in `pyproject.toml`.
Declare development tools in the `dev` optional dependency group, and keep
`requirements-dev.txt` as a convenient entry point that installs that group.
The exact supported Python version is maintained separately in
`.python-version` and `requires-python`.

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
