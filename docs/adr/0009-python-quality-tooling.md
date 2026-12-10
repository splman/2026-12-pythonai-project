# 0009: Python quality tooling

## Status

Accepted

## Context

The project needs separate commands to measure coverage, check style and
docstrings, run mutation tests, and verify formatting.

## Decision

Add Coverage.py, Flake8, pydocstyle, Cosmic Ray, and Ruff as development
dependencies. Provide dedicated Windows batch and Bash launchers alongside
Python entry points for each check. Launchers require the project virtual
environment and return the underlying tool's failure status. Coverage
measures unit tests against `src/`; Cosmic Ray mutates `src/` and runs the
unit test suite for each mutation.

The Cosmic Ray session is stored in `.cosmic-ray/session.sqlite`, which is
ignored by Git. Each launcher returns the underlying tool's failure status
so failed checks are visible to scripts and CI.

```pycon
>>> import tomllib
>>>
>>>
>>> with open("cosmic-ray.toml", "rb") as config_file:
...     config = tomllib.load(config_file)
>>> config["cosmic-ray"]["module-path"]
'src'
>>> config["cosmic-ray"]["test-command"]
'python -m unittest discover -s tests'
```

## Consequences

Each check can be run independently from the repository root. Mutation
testing can take significantly longer than the other checks because it
runs the unit tests once for each generated mutant.
