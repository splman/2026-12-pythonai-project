"""Behave steps for dragon position."""

from behave import given, then, when
from behave.runner import Context

from src.dragon import Dragon
from src.position import Position


@given('Dragon is created with name "Wawelski"')
def step_create_wawelski_for_position(context: Context) -> None:
    """Create Wawelski before the position retrieval scenario.

    Example:
        >>> from types import SimpleNamespace
        >>> context = SimpleNamespace()
        >>> step_create_wawelski_for_position(context)
        >>> context.dragon.name
        'Wawelski'
    """
    context.dragon = Dragon("Wawelski")


@given("Position x is {x:d}")
def step_set_position_x(context: Context, x: int) -> None:
    """Set the horizontal coordinate in the scenario context.

    Example:
        >>> from types import SimpleNamespace
        >>> context = SimpleNamespace(dragon=Dragon("Wawelski"))
        >>> step_set_position_x(context, 1)
        >>> context.dragon.x
        1
    """
    context.dragon.x = x


@given("Position y is {y:d}")
def step_set_position_y(context: Context, y: int) -> None:
    """Set the vertical coordinate in the scenario context.

    Example:
        >>> from types import SimpleNamespace
        >>> context = SimpleNamespace(dragon=Dragon("Wawelski"))
        >>> step_set_position_y(context, 2)
        >>> context.dragon.y
        2
    """
    context.dragon.y = y


@when("Gets position")
def step_get_position(context: Context) -> None:
    """Retrieve the dragon's current position.

    Example:
        >>> from types import SimpleNamespace
        >>> dragon = Dragon("Wawelski", Position(1, 2))
        >>> context = SimpleNamespace(dragon=dragon)
        >>> step_get_position(context)
        >>> context.result
        '(1, 2)'
    """
    context.result = context.dragon.get_position()


@when("Sets position x={x:d} y={y:d}")
def step_set_position(context: Context, x: int, y: int) -> None:
    """Set both coordinates on the dragon.

    Example:
        >>> from types import SimpleNamespace
        >>> context = SimpleNamespace(dragon=Dragon("Wawelski"))
        >>> step_set_position(context, 10, 20)
        >>> context.dragon.get_position()
        '(10, 20)'
    """
    context.dragon.set_position(x, y)


@when("The position object's coordinates are x={x:d} y={y:d}")
def step_update_position_object(context: Context, x: int, y: int) -> None:
    """Update coordinates through the composed position object.

    Example:
        >>> from types import SimpleNamespace
        >>> context = SimpleNamespace(dragon=Dragon("Wawelski"))
        >>> step_update_position_object(context, 3, 4)
        >>> context.dragon.get_position()
        '(3, 4)'
    """
    context.dragon.position.x = x
    context.dragon.position.y = y


@then('Result is exactly "{position}"')
def step_result_is_exact_position(context: Context, position: str) -> None:
    """Verify the exact position string returned by the dragon.

    Example:
        >>> from types import SimpleNamespace
        >>> context = SimpleNamespace(result="(1, 2)")
        >>> step_result_is_exact_position(context, "(1, 2)")
    """
    assert context.result == position


@when('Dragon is created with name "Wawelski" and position x=50 y=100')
def step_create_dragon_at_position(context: Context) -> None:
    """Create the dragon at the specified position.

    Example:
        >>> from types import SimpleNamespace
        >>> context = SimpleNamespace()
        >>> step_create_dragon_at_position(context)
        >>> (context.dragon.x, context.dragon.y)
        (50, 100)
    """
    context.dragon = Dragon("Wawelski", Position(50, 100))


@then("Position x is {x:d}")
def step_position_x(context: Context, x: int) -> None:
    """Verify the horizontal coordinate.

    Example:
        >>> from types import SimpleNamespace
        >>> context = SimpleNamespace(dragon=Dragon("Wawelski"))
        >>> step_position_x(context, 0)
    """
    assert context.dragon.x == x


@then("Position y is {y:d}")
def step_position_y(context: Context, y: int) -> None:
    """Verify the vertical coordinate.

    Example:
        >>> from types import SimpleNamespace
        >>> context = SimpleNamespace(
        ...     dragon=Dragon("Wawelski", Position(y=100))
        ... )
        >>> step_position_y(context, 100)
    """
    assert context.dragon.y == y
