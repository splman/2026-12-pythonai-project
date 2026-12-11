# 0021: Dragon status

## Status

Accepted

## Context

Gameplay needs a human-readable status derived from a dragon's health.

## Decision

Expose `Dragon.status` as a read-only property computed from the current
health, treated as a percentage of the maximum of 100, like `is_dead`.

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

The status cannot diverge from health. Supporting a maximum health other
than 100 would require computing a ratio instead of using health directly.
