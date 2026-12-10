# 0019: Cosmic Ray

## Status

Accepted

## Context

Passing tests alone does not show whether assertions detect changes to
application behavior.

## Decision

Use Cosmic Ray for mutation testing of the `src` package. Configure it to run
the `unittest` suite for generated mutations and provide a dedicated
launcher. Keep its session artifacts under `.cosmic-ray/`.

```pycon
>>> from pathlib import Path
>>> import tomllib
>>>
>>>
>>> config = tomllib.loads(
...     Path("cosmic-ray.toml").read_text(encoding="utf-8")
... )
>>> config["cosmic-ray"]["module-path"]
'src'
```

## Consequences

Mutation testing provides a separate measure of test effectiveness. It takes
longer than regular unit tests because the test suite runs repeatedly.
