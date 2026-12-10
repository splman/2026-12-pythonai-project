# 0012: Python

## Status

Accepted

## Context

The project needs a consistent Python interpreter version for local
development and continuous integration.

## Decision

Use Python as the implementation language. Record the project interpreter in
`.python-version`, and keep `requires-python` in `pyproject.toml` compatible
with that version. GitHub Actions reads the version from `.python-version`.

```pycon
>>> from pathlib import Path
>>>
>>>
>>> Path(".python-version").read_text(encoding="utf-8").strip()
'3.15'
```

## Consequences

Local development and CI can select the same interpreter version from the
tracked version file. Raising or lowering the supported version requires
updating the version file and project metadata together.
