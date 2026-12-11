# pylint: disable=missing-module-docstring,missing-function-docstring
from behave import given, then, when
from behave.runner import Context

from src.battle import fight
from src.dragon import Dragon
from src.hero import Hero


@given('Hero is created with name "{name}"')
def step_create_hero(context: Context, name: str) -> None:
    context.hero = Hero(name)


@given('Dragon is created with name "{name}"')
def step_create_named_dragon(context: Context, name: str) -> None:
    context.dragon = Dragon(name)


@given("Hero carries {gold:d} gold")
def step_hero_carries_gold(context: Context, gold: int) -> None:
    context.hero.gold = gold


@when("Hero is created without a name")
def step_create_nameless_hero(context: Context) -> None:
    context.error = None
    try:
        Hero()
    except ValueError as error:
        context.error = str(error)


@when("Hero is moved to {x:d}, {y:d}")
def step_move_hero_to(context: Context, x: int, y: int) -> None:
    context.hero.set_position(x, y)


@when("Hero moves left {left:d} and down {down:d}")
def step_hero_moves(context: Context, left: int, down: int) -> None:
    context.hero.move_left(left)
    context.hero.move_down(down)


@when("Hero takes {damage:d} damage")
def step_hero_takes_damage(context: Context, damage: int) -> None:
    context.hero.take_damage(damage)


@when("Hero fights the Dragon")
def step_hero_fights_dragon(context: Context) -> None:
    fight(context.dragon, context.hero)


@then('Hero creation fails with "{message}"')
def step_hero_creation_fails(context: Context, message: str) -> None:
    assert context.error == message


@then('Hero class is "{character_class}"')
def step_hero_class(context: Context, character_class: str) -> None:
    assert context.hero.character_class == character_class


@then('Hero position is "{position}"')
def step_hero_position(context: Context, position: str) -> None:
    assert context.hero.get_position() == position


@then('Hero texture is "{texture}"')
def step_hero_texture(context: Context, texture: str) -> None:
    assert context.hero.texture == texture


@then('Hero dropped {gold:d} gold at "{position}"')
def step_hero_dropped_gold(
    context: Context, gold: int, position: str
) -> None:
    assert context.hero.dropped_gold == gold
    assert context.hero.last_position == position


@then("exactly one of them is dead")
def step_exactly_one_dead(context: Context) -> None:
    assert context.dragon.is_dead != context.hero.is_dead
