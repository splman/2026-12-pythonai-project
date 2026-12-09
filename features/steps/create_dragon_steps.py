# pylint: disable=missing-module-docstring,missing-function-docstring

from behave import then, when
from behave.runner import Context

from src.dragon import Dragon


@then('Name is "Wawelski"')
def step_dragon_name(context: Context) -> None:
    assert context.dragon.name == "Wawelski"


@when("Dragon is created without name")
def step_create_dragon_without_name(context: Context) -> None:
    try:
        context.dragon = Dragon()
    except ValueError as error:
        context.error = error


@then('Raise an error with message "Dragon name is required"')
def step_raise_error_with_message(context: Context) -> None:
    assert isinstance(context.error, ValueError)
    assert str(context.error) == "Dragon name is required"
