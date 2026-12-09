# Dragon project

The project provides a `Dragon` domain model.

## Usage

```pycon
>>> from src.dragon import Dragon
>>> dragon = Dragon("Wawelski")
>>> dragon.name
'Wawelski'
>>> 50 <= dragon.health <= 100
True
```

Each dragon receives a randomly generated integer `health` value between
50 and 100, inclusive, when created.

Dragons start at position `(0, 0)` by default, corresponding to the
top-left corner of the screen. Initial coordinates can also be specified:

```pycon
>>> dragon = Dragon("Wawelski")
>>> (dragon.x, dragon.y)
(0, 0)
>>> dragon = Dragon("Wawelski", x=50, y=100)
>>> (dragon.x, dragon.y)
(50, 100)
>>> dragon.get_position()
'(50, 100)'
```

Creating a dragon without a name raises an error:

```pycon
>>> Dragon()
Traceback (most recent call last):
ValueError: Dragon name is required
```

## Executable scripts

Run the demo with the Windows launcher:

```powershell
.\bin\run_demo.bat
```

Run unittest, doctest, and Behave suites with:

```powershell
.\bin\run_tests.bat
```
