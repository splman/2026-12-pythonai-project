# Dragon Class

The project provides a `Dragon` domain model.

## Project map

```text
.
├── bin/       Application, test, and CI-support scripts
├── docs/      Project documentation
│   └── adr/   Architecture Decision Records
├── features/  Behavior-driven feature specifications and steps
├── src/       Application and domain code
└── tests/     Automated unit and property-based tests
```

## Where to find

- Dragon behavior and position: `src/dragon.py` and `src/position.py`
- Demo use case: `src/main.py`
- Unit tests: `tests/unit/domain/`
- Behavior specifications: `features/`
- Project setup and development tools: `pyproject.toml`
- Continuous integration workflow: `.github/workflows/tests.yml`
- Release history: `CHANGELOG.md`

## Features

- Create named dragons with random initial health from 50 to 100.
- Set, retrieve, and move a bounded 3D position in six directions.
- Deal random damage from 5 to 20 and apply damage to a dragon.
- Dead dragons cannot deal damage, take damage, or move; see
  `docs/dragon-death.md`.
- Detect when a dragon's health reaches zero, display its death message, and
  show a random gold drop from 1 to 100.
- Show `img/dragon/alive.png` while a dragon lives and `img/dragon/dead.png`
  once it dies via `Dragon.texture`.
- Report a health-based status (`Full Health`, `Injured`, `Badly Wounded`,
  `Near Death`, `Dead`) via `Dragon.status`; see `docs/dragon-status.md`.
- Create the hero "Alice" (25-75 health, 1-12 damage, `Warrior`) that moves,
  takes damage, and drops its gold on death, and run a turn-based `fight`
  against a dragon; see `docs/hero.md`.

## Behaviour

The expected behaviour is described in Gherkin scenarios and tested with
Behave. The scenarios cover dragon creation and validation, health and damage,
death messages, and position changes. They focus on observable outcomes so
the same requirements can be checked independently of implementation details.

## Development setup

The project metadata, Python requirement, and development dependencies are
declared in `pyproject.toml`. Install the project and its development tools
into a project virtual environment from the repository root:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -e ".[dev]"
```

On Linux or macOS, use:

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -e ".[dev]"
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

Run the application entry point to create the Wawelski dragon at
`(50, 100, 0)`, demonstrate the missing-name error, move it in three
dimensions (including flight and a dive), and display the complete use case:

```pycon
>>> from unittest.mock import patch
>>> from src.main import main
>>>
>>>
>>> with patch("src.dragon.random.randint", side_effect=[75, 12, 42]):
...     main()
Wawelski
Missing-name example: Dragon name is required
(50, 100, 0)
(10, 20, 0)
(0, 40, 0)
(15, 40, 0)
(30, 35, 0)
(30, 40, 0)
Flight: (30, 40, 10)
Dive: (30, 40, -5)
Damage: 12
Health after 10 damage: 65
Is dead: False
Health after 20 damage: 45
Is dead: False
Health after 30 damage: 15
Is dead: False
Health after 40 damage: 0
Dragon Wawelski is dead
42 gold dropped
Is dead: True
Health after 50 damage: 0
Is dead: True
0
```

Each dragon receives a randomly generated integer `health` value between
50 and 100, inclusive, when created.

A dragon is dead when its health is zero or lower. The `is_dead` property
reports this state:

```pycon
>>> from src.dragon import Dragon
>>>
>>>
>>> dragon = Dragon("Wawelski")
>>> dragon.health = 0
>>> dragon.is_dead
True
```

When a dragon dies, the demo displays its death message and a random gold
drop between 1 and 100:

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

The `GoldDropGenerator` can also be used independently:

```pycon
>>> from src.gold_drop_generator import GoldDropGenerator
>>>
>>>
>>> GoldDropGenerator(lambda minimum, maximum: minimum).generate()
1
```

Dragons can take damage with `take_damage`. Health cannot fall below zero:

```pycon
>>> dragon = Dragon("Wawelski")
>>> dragon.health = 3
>>> dragon.take_damage(2)
>>> dragon.health
1
```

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

Dragons start at position `(0, 0, 0)` by default, corresponding to the
top-left corner of the screen at zero depth. Initial coordinates can also be
specified; omitted coordinates default to zero:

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
'(50, 100, 0)'
```

Set x and y with `set_position`; omit z to preserve its current value:

```pycon
>>> dragon.set_position(10, 20)
>>> dragon.get_position()
'(10, 20, 0)'
```

Move the dragon in any of six directions. Forward increases z and backward
decreases z:

```pycon
>>> dragon = Dragon("Wawelski", Position(10, 20))
>>>
>>>
>>> dragon.move_right(15)
>>> dragon.move_up(5)
>>> dragon.move_left(10)
>>> dragon.move_down(20)
>>> dragon.move_forward(10)
>>> dragon.move_backward(5)
>>> dragon.get_position()
'(15, 35, 5)'
```

The x, y and z coordinates are limited to 0..1920, 0..1080 and -100..100
respectively. Construction, setting, and each movement clamp to the nearest
boundary. Direct assignments through either the dragon or its `Position` are
also clamped and remain synchronized:

```pycon
>>> dragon.position.x = 1
>>> dragon.y = 2
>>> dragon.z = 250
>>> dragon.get_position()
'(1, 2, 100)'
>>> dragon.set_position(10, 20)
>>> dragon.get_position()
'(10, 20, 100)'
>>> dragon.set_position(10, 20, -250)
>>> dragon.get_position()
'(10, 20, -100)'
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

On Linux or macOS, use:

```bash
bash bin/run_demo.sh
```

Run unit, source and Markdown doctests, Hypothesis, and Behave suites with
the Bash launcher:

```bash
bash bin/run_tests.sh
```

On Windows, run:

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

Run Pylint independently of the test suite on Windows:

```powershell
.\bin\run_pylint.bat
```

On Linux or macOS, use:

```bash
bash bin/run_pylint.sh
```

The launchers require `.venv` and return Pylint's exit status. Pylint checks
`src`, `bin`, `tests`, and `features/steps`.

## Code quality and coverage

The development dependencies also include Coverage.py, Flake8, pydocstyle,
Cosmic Ray, and Ruff. On Windows, run these checks independently:

```powershell
.\bin\test-coverage.bat
.\bin\test-codestyle.bat
.\bin\test-documentation.bat
.\bin\test-mutation.bat
.\bin\test-formatter.bat
```

On Linux or macOS, use the matching Bash launchers:

```bash
bash bin/test-coverage.sh
bash bin/test-codestyle.sh
bash bin/test-documentation.sh
bash bin/test-mutation.sh
bash bin/test-formatter.sh
```

Coverage measures the unit tests against `src/`. Flake8 checks application
code, launchers, tests, and Behave steps; pydocstyle checks production-code
docstrings; Ruff checks formatting without changing files. Cosmic Ray mutates
`src/`, runs the unit test suite for each mutation, and reports the results.
Its session files are stored under `.cosmic-ray/`.
