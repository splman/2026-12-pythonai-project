"""Behave steps for initial dragon health."""

from behave import then
from behave.runner import Context


@then("Health is between 50 and 100")
def step_health_is_in_range(context: Context) -> None:
    """Verify that the dragon has health within the inclusive range.

    Example:
        >>> from types import SimpleNamespace
        >>> dragon = SimpleNamespace(health=75)
        >>> step_health_is_in_range(SimpleNamespace(dragon=dragon))
    """
    assert isinstance(context.dragon.health, int)
    assert 50 <= context.dragon.health <= 100
