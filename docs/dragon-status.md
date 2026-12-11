# Dragon status

`Dragon.status` maps health, treated as a percentage of 100, to a label:

| Health  | Status          |
| ------- | --------------- |
| 100     | `Full Health`   |
| 75-99   | `Injured`       |
| 25-74   | `Badly Wounded` |
| 1-24    | `Near Death`    |
| 0, less | `Dead`          |

```pycon
>>> from src.dragon import Dragon
>>>
>>>
>>> dragon = Dragon("Wawelski")
>>> dragon.health = 100
>>> dragon.status
'Full Health'
>>> dragon.health = 80
>>> dragon.status
'Injured'
>>> dragon.health = 50
>>> dragon.status
'Badly Wounded'
>>> dragon.health = 10
>>> dragon.status
'Near Death'
>>> dragon.health = 0
>>> dragon.status
'Dead'
```
