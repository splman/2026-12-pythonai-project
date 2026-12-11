# Dragon texture

The `texture` property returns the image matching the dragon's life state:
`img/dragon/alive.png` while it lives and `img/dragon/dead.png` once its
health is zero or lower.

```pycon
>>> from src.dragon import Dragon
>>>
>>>
>>> dragon = Dragon("Wawelski")
>>> dragon.texture
'img/dragon/alive.png'
>>> dragon.health = 0
>>> dragon.texture
'img/dragon/dead.png'
```
