# 0011: Dragon death state

## Status

Accepted

## Context

Gameplay needs to identify when a dragon has no health remaining, including
health values below zero that may be assigned by other game logic.

## Decision

Expose `Dragon.is_dead` as a read-only property derived from the current
health (`health <= 0`), rather than storing a separate mutable death flag.

```pycon
>>> from src.dragon import Dragon
>>>
>>>
>>> dragon = Dragon("Wawelski")
>>> dragon.health = 0
>>> dragon.is_dead
True
```

## Consequences

The death state cannot become inconsistent with health. Damage handling still
clamps health to zero, while the property correctly handles any nonpositive
health value.
