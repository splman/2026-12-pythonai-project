# Hero and battle

`Hero("Alice")` has 25-75 health, deals 1-12 damage, is a `Warrior` by
default, starts at the origin and uses `img/alice/alive.png` or
`img/alice/dead.png`. On death it drops all gold and records its last
position. `fight` runs turns (dragon first, hero second) until one dies.

```pycon
>>> from src.battle import fight
>>> from src.dragon import Dragon
>>> from src.hero import Hero
>>>
>>>
>>> hero = Hero("Alice")
>>> hero.character_class
'Warrior'
>>> hero.set_position(10, 20)
>>> hero.move_left(10)
>>> hero.get_position()
'(0, 20, 0)'
>>> hero.gold = 40
>>> hero.take_damage(1000)
>>> hero.dropped_gold, hero.last_position, hero.texture
(40, '(0, 20, 0)', 'img/alice/dead.png')
>>> hero, dragon = Hero("Alice"), Dragon("Wawelski")
>>> fight(dragon, hero).is_dead
False
```
