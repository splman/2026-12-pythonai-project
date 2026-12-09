# Dragon project

The project provides a `Dragon` domain model.

## Development setup

The project metadata, Python requirement, and development dependencies are
declared in `pyproject.toml`. Install the project and its development tools
from the repository root with:

```powershell
python -m pip install -e ".[dev]"
```

`requirements-dev.txt` provides the equivalent installation for scripts and
CI workflows.

## Usage

```pycon
>>> from src.dragon import Dragon
>>>
>>>
>>> dragon = Dragon("Wawelski")
>>> dragon.name
'Wawelski'
>>> 50 <= dragon.health <= 100
True
```

Run the application entry point to create the Wawelski dragon at `(50, 100)`,
move it to `(10, 20)`, and display both positions:

```pycon
>>> from unittest.mock import patch
>>> from main import main
>>>
>>>
>>> with patch("src.dragon.random.randint", side_effect=[75, 12]):
...     main()
Wawelski
(50, 100)
(10, 20)
(0, 40)
(5, 40)
(20, 35)
(20, 40)
Damage: 12
0
```

Each dragon receives a randomly generated integer `health` value between
50 and 100, inclusive, when created.

Dragons can deal a random integer amount of damage from 5 to 20, inclusive:

```pycon
>>> from unittest.mock import patch
>>> from src.dragon import Dragon
>>>
>>>
>>> with patch("src.dragon.random.randint", side_effect=[75, 12]):
...     Dragon("Wawelski").deal_damage()
12
```

Dragons start at position `(0, 0)` by default, corresponding to the
top-left corner of the screen. Initial coordinates can also be specified:

```pycon
>>> dragon = Dragon("Wawelski")
>>> (dragon.x, dragon.y)
(0, 0)
>>> from src.position import Position
>>>
>>>
>>> dragon = Dragon("Wawelski", Position(50, 100))
>>> (dragon.x, dragon.y)
(50, 100)
>>> dragon.get_position()
'(50, 100)'
```

Set both coordinates at once with `set_position`:

```pycon
>>> dragon.set_position(10, 20)
>>> dragon.get_position()
'(10, 20)'
```

Move the dragon in any of the four directions:

```pycon
>>> dragon = Dragon("Wawelski", Position(10, 20))
>>>
>>>
>>> dragon.move_right(15)
>>> dragon.move_up(5)
>>> dragon.move_left(10)
>>> dragon.move_down(20)
>>> dragon.get_position()
'(15, 35)'
```

The dragon owns a `Position` object. The existing `x` and `y` attributes
remain available and stay synchronized with that object:

```pycon
>>> dragon.position.x = 1
>>> dragon.y = 2
>>> dragon.get_position()
'(1, 2)'
```

Creating a dragon without a name raises an error:

```pycon
>>> Dragon()
Traceback (most recent call last):
...
ValueError: Dragon name is required
```

## Executable scripts

Run the demo with the Windows launcher:

```powershell
.\bin\run_demo.bat
```

Run unit, source and Markdown doctests, Hypothesis, and Behave suites with:

```powershell
.\bin\run_tests.bat
```

The same test suites can be run manually in GitHub Actions. Open the
repository's **Actions** tab, select **Tests**, and choose **Run workflow**.

## Static analysis

Install Pylint in the project's virtual environment:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements-dev.txt
```

Run Pylint independently of the test suite:

```powershell
.\bin\run_pylint.bat
```

On other platforms, run `python bin/run_pylint.py` with the virtual
environment activated. The launcher checks `src`, `bin`, `tests`, and
`features/steps` and returns Pylint's exit status.
