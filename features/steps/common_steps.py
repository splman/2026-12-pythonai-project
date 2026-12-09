# pylint: disable=missing-module-docstring,missing-function-docstring
from behave import given, step, then
from behave.runner import Context

from src.dragon import Dragon


@given("Dragon does not exist")
def step_dragon_does_not_exist(context: Context) -> None:
    context.dragon = None


@step('Dragon is created with name "Wawelski"')
def step_create_wawelski_dragon(context: Context) -> None:
    context.dragon = Dragon("Wawelski")


@then("Dragon exists")
def step_dragon_exists(context: Context) -> None:
    assert isinstance(context.dragon, Dragon)
