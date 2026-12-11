# 0003: Initial dragon position

## Status

Accepted

## Context

A dragon needs an initial position on a screen whose top-left corner is
the origin `(0, 0, 0)`.

## Decision

Store the initial coordinates in a `Position` object passed to `Dragon` at
creation. A default position object is created for each dragon. Coordinates
are clamped to x 0..1920, y 0..1080, and z -100..100, on construction and
every assignment, including movement.

```pycon
>>> from src.dragon import Dragon
>>> from src.position import Position
>>>
>>>
>>> dragon = Dragon("Wawelski", Position(50, 100))
>>> (dragon.x, dragon.y, dragon.z)
(50, 100, 0)
>>> dragon.move_left(100)
>>> dragon.move_forward(150)
>>> dragon.get_position()
'(0, 100, 100)'
```

## Consequences

Existing two-coordinate calls continue to work with z defaulting to zero.
Fractional coordinates are supported; values outside the bounds are clamped.
