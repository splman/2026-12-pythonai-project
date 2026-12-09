# 0002: Initial dragon health

## Status

Accepted

## Context

Each new dragon needs random initial health between 50 and 100, inclusive.

## Decision

Generate an integer with Python's standard-library `random.randint` when a
valid dragon is created and store it in the public `health` attribute.

```pycon
>>> from src.dragon import Dragon
>>>
>>>
>>> dragon = Dragon("Wawelski")
>>> 50 <= dragon.health <= 100
True
```

## Consequences

Each creation makes a separate random draw; different dragons can still
receive the same health. This is not intended for security-sensitive use.
