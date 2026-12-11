# pylint: disable=missing-module-docstring,missing-function-docstring
from behave import then, when
from behave.runner import Context


@when("Dragon health is {health:d}%")
def step_set_dragon_health_percent(context: Context, health: int) -> None:
    context.healths = [health]


@when("Dragon health is between {low:d}% and {high:d}%")
def step_set_dragon_health_range(
    context: Context, low: int, high: int
) -> None:
    context.healths = [low, (low + high) // 2, high]


@then('Dragon status is "{status}"')
def step_dragon_status_is(context: Context, status: str) -> None:
    for health in context.healths:
        context.dragon.health = health
        assert context.dragon.status == status
