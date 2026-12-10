# pylint: disable=missing-module-docstring,missing-function-docstring

import re
from contextlib import redirect_stdout
from io import StringIO

from behave import given, then, when
from behave.runner import Context

from src.main import display_death_message


@given("Health is 3")
def step_health_is_three(context: Context) -> None:
    context.dragon.health = 3


@when("Health is {health:d}")
def step_set_health(context: Context, health: int) -> None:
    context.dragon.health = health
    output = StringIO()
    with redirect_stdout(output):
        display_death_message(context.dragon)
    context.output = output.getvalue()


@then("Health is between 50 and 100")
def step_health_is_in_range(context: Context) -> None:
    assert isinstance(context.dragon.health, int)
    assert 50 <= context.dragon.health <= 100


@when("Takes damage 2")
def step_takes_damage(context: Context) -> None:
    context.dragon.take_damage(2)


@then("Health is 1")
def step_health_is_one(context: Context) -> None:
    assert context.dragon.health == 1


@then("Is dead")
def step_dragon_is_dead(context: Context) -> None:
    assert context.dragon.is_dead


@then('Text "Dragon Wawelski is dead" is displayed')
def step_death_message_is_displayed(context: Context) -> None:
    assert context.output.startswith("Dragon Wawelski is dead\n")


@then('Text "AMOUNT gold dropped" is displayed')
def step_gold_drop_is_displayed(context: Context) -> None:
    match = re.search(r"^(\d+) gold dropped$", context.output, re.MULTILINE)
    assert match is not None
    assert 1 <= int(match.group(1)) <= 100
