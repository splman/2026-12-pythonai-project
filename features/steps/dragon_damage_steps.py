# pylint: disable=missing-module-docstring,missing-function-docstring

from behave import then, when
from behave.runner import Context


@when("Makes damage")
def step_dragon_makes_damage(context: Context) -> None:
    context.damage = context.dragon.deal_damage()


@then("Result is between 5 and 20")
def step_damage_is_in_range(context: Context) -> None:
    assert 5 <= context.damage <= 20
