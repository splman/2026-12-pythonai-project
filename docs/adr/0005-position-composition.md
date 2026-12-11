# 0005: Compose dragons with a position

## Status

Accepted

## Context

Dragon position is a distinct concept that can be represented independently
from the dragon while retaining the existing coordinate interface.

## Decision

Each dragon owns a mutable `Position` object. The `x` and `y` properties
delegate to that object, and `get_position()` delegates formatting to it.

```pycon
>>> from src.dragon import Dragon
>>> from src.position import Position
>>>
>>>
>>> dragon = Dragon("Wawelski", Position(1, 2))
>>> dragon.position.x = 3
>>> dragon.x
3
>>> dragon.get_position()
'(3, 2, 0)'
```

## Consequences

Position has a single source of truth, and each dragon has an independent
position. Existing coordinate reads, writes, constructor arguments, and
formatted position strings remain supported.
