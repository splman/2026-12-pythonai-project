# 0001: Dragon domain model

## Status

Accepted

## Context

Gameplay needs a domain object that represents a named dragon and rejects
instances that do not have a usable name.

## Decision

Represent each dragon with the `Dragon` class. Store the supplied name as a
public string attribute and raise `ValueError` if the name is missing or
blank.

```pycon
>>> from src.dragon import Dragon
>>>
>>>
>>> Dragon("Wawelski").name
'Wawelski'
>>> Dragon()
Traceback (most recent call last):
...
ValueError: Dragon name is required
```

## Consequences

Application code and tests share one domain model and can inspect a dragon's
name directly.
