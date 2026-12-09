# 0003: Initial dragon position

## Status

Accepted

## Context

A dragon needs an initial position on a screen whose top-left corner is
the origin `(0, 0)`.

## Decision

Store the initial coordinates as public `x` and `y` attributes on `Dragon`.
Both constructor parameters default to zero and can be supplied independently.
No screen boundaries are imposed.

```pycon
>>> from src.dragon import Dragon
>>> dragon = Dragon("Wawelski", x=50, y=100)
>>> (dragon.x, dragon.y)
(50, 100)
```

## Consequences

Existing calls continue to create dragons at the origin. Callers may provide
other coordinates, including negative or fractional values.
