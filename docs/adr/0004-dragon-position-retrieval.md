# 0004: Dragon position retrieval

## Status

Accepted

## Context

Gameplay code needs to read a dragon's current position in a consistent,
human-readable format.

## Decision

Expose `Dragon.get_position()`, which returns the current `x`, `y`, and `z`
coordinates in the exact tuple format `(<x>, <y>, <z>)`.

```pycon
>>> from src.dragon import Dragon
>>> from src.position import Position
>>>
>>>
>>> dragon = Dragon("Wawelski", Position(1, 2))
>>> dragon.get_position()
'(1, 2, 0)'
```

## Consequences

Callers receive a string rather than a tuple because this method is intended
for presentation. Coordinate attributes remain publicly readable and mutable.
The addition of z changes the string format for existing consumers.
