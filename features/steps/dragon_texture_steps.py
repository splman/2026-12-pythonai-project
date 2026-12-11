# pylint: disable=missing-module-docstring,missing-function-docstring
from behave import then, when
from behave.runner import Context


@when("Dragon health is {health:d}")
def step_set_dragon_health(context: Context, health: int) -> None:
    context.dragon.health = health


@then('Dragon texture is "{texture}"')
def step_dragon_texture_is(context: Context, texture: str) -> None:
    assert context.dragon.texture == texture
