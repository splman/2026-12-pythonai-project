# pylint: disable=missing-module-docstring,missing-function-docstring

from behave import given, then, when
from behave.runner import Context


@given("Dragon has 0 health")
def step_dragon_has_zero_health(context: Context) -> None:
    context.dragon.health = 0
    context.position_before = context.dragon.get_position()


@when("Dragon takes {damage:d} damage")
def step_dragon_takes_damage(context: Context, damage: int) -> None:
    context.dragon.take_damage(damage)


@when("Dragon moves right by {distance:d}")
def step_dragon_moves_right(context: Context, distance: int) -> None:
    context.dragon.move_right(distance)


@then("Result is 0")
def step_result_is_zero(context: Context) -> None:
    assert context.damage == 0


@then("Dragon health is 0")
def step_dragon_health_is_zero(context: Context) -> None:
    assert context.dragon.health == 0


@then("Dragon position is unchanged")
def step_dragon_position_unchanged(context: Context) -> None:
    assert context.dragon.get_position() == context.position_before
