# Dragon project

The project provides a `Dragon` domain model.

## Usage

```pycon
>>> from src.dragon import Dragon
>>> dragon = Dragon("Wawelski")
>>> dragon.name
'Wawelski'

Creating a dragon without a name raises an error:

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
