# Dragon death state

A dragon is dead when its health is zero or lower. The `is_dead` property
evaluates the current health whenever it is accessed:

```pycon
>>> from src.dragon import Dragon
>>>
>>>
>>> dragon = Dragon("Wawelski")
>>> dragon.health = 0
>>> dragon.is_dead
True
>>> dragon.health = -1
>>> dragon.is_dead
True
```

Damage taken through `take_damage` is clamped at zero, so a dragon cannot
reach negative health through normal damage handling.

The demo displays a message when the dragon reaches zero health:

```pycon
>>> from src.dragon import Dragon
>>> from src.main import display_death_message
>>>
>>>
>>> dragon = Dragon("Wawelski")
>>> dragon.health = 0
>>> display_death_message(dragon)
Dragon Wawelski is dead
```
