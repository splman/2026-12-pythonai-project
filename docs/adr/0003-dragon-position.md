# 0003: Initial dragon position

## Status

Accepted

## Context

A dragon needs an initial position on a screen whose top-left corner is
the origin `(0, 0)`.

## Decision

Store the initial coordinates in a `Position` object passed to `Dragon` at
creation. Each dragon receives its own position object. No screen boundaries
are imposed.

```pycon
>>> from src.dragon import Dragon
>>> from src.position import Position
>>>
>>>
>>> dragon = Dragon("Wawelski", Position(50, 100))
>>> (dragon.x, dragon.y)
(50, 100)
```

## Consequences

Existing calls continue to create dragons at the origin. Callers may provide
other coordinates, including negative or fractional values.
