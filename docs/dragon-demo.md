# Dragon demo: flight and diving

The Wawelski demo in `src.main` shows flight by increasing z and a dive below
the surface by decreasing z. These movements use the existing depth API:

```pycon
>>> from src.dragon import Dragon
>>> from src.position import Position
>>>
>>>
>>> dragon = Dragon("Wawelski", Position(30, 40))
>>> dragon.move_forward(10)
>>> dragon.get_position()
'(30, 40, 10)'
>>> dragon.move_backward(15)
>>> dragon.get_position()
'(30, 40, -5)'
```

The demo also catches and displays the expected missing-name error before
continuing with movement, damage, death, and the gold drop.
