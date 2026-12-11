# pylint: disable=missing-module-docstring,missing-function-docstring

from behave import given, then, when
from behave.runner import Context

from src.dragon import Dragon
from src.position import Position


@given("Position is created with x={x:d} y={y:d}")
def step_create_position(context: Context, x: int, y: int) -> None:
    context.position = Position(x, y)


@then("Position coordinates are x={x:d} y={y:d}")
def step_position_coordinates(context: Context, x: int, y: int) -> None:
    assert (context.position.x, context.position.y) == (x, y)


@given("Position x is {x:d}")
def step_set_position_x(context: Context, x: int) -> None:
    context.dragon.x = x


@given("Position y is {y:d}")
def step_set_position_y(context: Context, y: int) -> None:
    context.dragon.y = y


@when("Gets position")
def step_get_position(context: Context) -> None:
    context.result = context.dragon.get_position()


@when("Sets position x={x:d} y={y:d}")
def step_set_position(context: Context, x: int, y: int) -> None:
    context.dragon.set_position(x, y)


@when("Sets position x={x:d} y={y:d} z={z:d}")
def step_set_position_3d(context: Context, x: int, y: int, z: int) -> None:
    context.dragon.set_position(x, y, z)


@when("The position object's coordinates are x={x:d} y={y:d}")
def step_update_position_object(context: Context, x: int, y: int) -> None:
    context.dragon.position.x = x
    context.dragon.position.y = y


@when("The position object's coordinates are x={x:d} y={y:d} z={z:d}")
def step_update_position_object_3d(
    context: Context, x: int, y: int, z: int
) -> None:
    context.dragon.position.x = x
    context.dragon.position.y = y
    context.dragon.position.z = z


@then('Result is exactly "{position}"')
def step_result_is_exact_position(context: Context, position: str) -> None:
    assert context.result == position


@when('Dragon is created with name "Wawelski" and position x=50 y=100')
def step_create_dragon_at_position(context: Context) -> None:
    context.dragon = Dragon("Wawelski", Position(50, 100))


@then("Position x is {x:d}")
def step_position_x(context: Context, x: int) -> None:
    assert context.dragon.x == x


@then("Position y is {y:d}")
def step_position_y(context: Context, y: int) -> None:
    assert context.dragon.y == y


@then("Position z is {z:d}")
def step_position_z(context: Context, z: int) -> None:
    assert context.dragon.z == z


@when("Changes position right by {distance:d}")
def step_move_right(context: Context, distance: int) -> None:
    context.dragon.move_right(distance)


@when("Changes position left by {distance:d}")
def step_move_left(context: Context, distance: int) -> None:
    context.dragon.move_left(distance)


@when("Changes position down by {distance:d}")
def step_move_down(context: Context, distance: int) -> None:
    context.dragon.move_down(distance)


@when("Changes position up by {distance:d}")
def step_move_up(context: Context, distance: int) -> None:
    context.dragon.move_up(distance)


@when("Changes position forward by {distance:d}")
def step_move_forward(context: Context, distance: int) -> None:
    context.dragon.move_forward(distance)


@when("Changes position backward by {distance:d}")
def step_move_backward(context: Context, distance: int) -> None:
    context.dragon.move_backward(distance)
