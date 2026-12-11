# Dragon status

The `status` property derives a label from the dragon's health percentage
(health points equal percentages, as maximum health is 100):

| Health      | Status          |
| ----------- | --------------- |
| 100%        | `Full Health`   |
| 99% - 75%   | `Injured`       |
| 74% - 25%   | `Badly Wounded` |
| 24% - 1%    | `Near Death`    |
| 0% or less  | `Dead`          |

```pycon
>>> from src.dragon import Dragon
>>>
>>>
>>> dragon = Dragon("Wawelski")
>>> dragon.health = 100
>>> dragon.status
'Full Health'
>>> dragon.health = 50
>>> dragon.status
'Badly Wounded'
>>> dragon.health = 0
>>> dragon.status
'Dead'
```
