# 0008: Random dragon damage

## Status

Accepted

## Context

Dragons need to deal a random amount of damage during gameplay.

## Decision

Add `Dragon.deal_damage()` to return an integer selected uniformly from 5
through 20, inclusive, using Python's standard-library `random.randint`.

```pycon
>>> from unittest.mock import patch
>>> from src.dragon import Dragon
>>>
>>>
>>> with patch("src.dragon.random.randint", side_effect=[75, 12]):
...     Dragon("Wawelski").deal_damage()
12
```

## Consequences

Each damage action makes an independent random draw. The range endpoints
are included, and the result is returned to the caller.
