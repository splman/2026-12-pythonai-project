"""Behave steps for the Dragon creation scenario."""

from behave import given, then, when

from src.dragon import Dragon


@given("Dragon does not exist")
def step_dragon_does_not_exist(context: object) -> None:
    """Verify that no dragon has been created in the scenario context.

    :param context: Behave scenario context.
    :return: None.

    Example:
        >>> context = type("Context", (), {})()
        >>> step_dragon_does_not_exist(context)
        >>> context.dragon is None
        True
    """
    context.dragon = None


@when('Dragon is created with name "Wawelski"')
def step_create_wawelski_dragon(context: object) -> None:
    """Create the Wawelski dragon.

    :param context: Behave scenario context.
    :return: None.

    Example:
        >>> context = type("Context", (), {})()
        >>> step_create_wawelski_dragon(context)
        >>> context.dragon.name
        'Wawelski'
    """
    context.dragon = Dragon("Wawelski")


@then("Dragon exists")
def step_dragon_exists(context: object) -> None:
    """Verify that the dragon exists.

    :param context: Behave scenario context.
    :return: None.

    Example:
        >>> context = type("Context", (), {"dragon": Dragon("Wawelski")})()
        >>> step_dragon_exists(context)
    """
    assert isinstance(context.dragon, Dragon)


@then('Name is "Wawelski"')
def step_dragon_name(context: object) -> None:
    """Verify the dragon name.

    :param context: Behave scenario context.
    :return: None.

    Example:
        >>> context = type("Context", (), {"dragon": Dragon("Wawelski")})()
        >>> step_dragon_name(context)
    """
    assert context.dragon.name == "Wawelski"


@when("Dragon is created without name")
def step_create_dragon_without_name(context: object) -> None:
    """Attempt to create a dragon without a name.

    :param context: Behave scenario context.
    :return: None.

    Example:
        >>> context = type("Context", (), {})()
        >>> step_create_dragon_without_name(context)
        >>> str(context.error)
        'Dragon name is required'
    """
    try:
        context.dragon = Dragon()
    except ValueError as error:
        context.error = error


@then('Raise an error with message "Dragon name is required"')
def step_raise_error_with_message(context: object) -> None:
    """Verify the missing-name error and message.

    :param context: Behave scenario context.
    :return: None.

    Example:
        >>> context = type(
        ...     "Context",
        ...     (),
        ...     {"error": ValueError("Dragon name is required")},
        ... )()
        >>> step_raise_error_with_message(context)
    """
    assert isinstance(context.error, ValueError)
    assert str(context.error) == "Dragon name is required"
