# pylint: disable=missing-module-docstring,missing-function-docstring

from behave import then
from behave.runner import Context


@then("Health is between 50 and 100")
def step_health_is_in_range(context: Context) -> None:
    assert isinstance(context.dragon.health, int)
    assert 50 <= context.dragon.health <= 100
