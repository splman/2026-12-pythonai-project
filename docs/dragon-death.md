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

A dead dragon cannot deal damage, take damage, or move:

```pycon
>>> from src.dragon import Dragon
>>>
>>>
>>> dragon = Dragon("Wawelski")
>>> dragon.health = 0
>>> dragon.deal_damage()
0
>>> dragon.take_damage(10)
>>> dragon.health
0
>>> dragon.move_right(10)
>>> dragon.get_position()
'(0, 0, 0)'
```

The demo displays a message and a random gold drop from 1 to 100 when the
dragon reaches zero health:

```pycon
>>> from unittest.mock import patch
>>> from src.dragon import Dragon
>>> from src.main import display_death_message
>>>
>>>
>>> dragon = Dragon("Wawelski")
>>> dragon.health = 0
>>> with patch("src.main.random.randint", return_value=25):
...     display_death_message(dragon)
Dragon Wawelski is dead
25 gold dropped
```

`GoldDropGenerator` owns the random range used for the reward and accepts a
random-number function for deterministic use:

```pycon
>>> from src.gold_drop_generator import GoldDropGenerator
>>>
>>>
>>> GoldDropGenerator(lambda minimum, maximum: minimum).generate()
1
```
