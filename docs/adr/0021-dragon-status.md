# 0021: Dragon status

## Status

Accepted

## Context

Gameplay needs a human-readable status describing how wounded a dragon is.

## Decision

Expose `Dragon.status` as a read-only property derived from current health,
as with `Dragon.is_dead`, instead of storing a mutable status field.

```pycon
>>> from src.dragon import Dragon
>>>
>>>
>>> dragon = Dragon("Wawelski")
>>> dragon.health = 24
>>> dragon.status
'Near Death'
```

## Consequences

The status can never disagree with health. Thresholds assume a maximum
health of 100, so health points equal percentages.
