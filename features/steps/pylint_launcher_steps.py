"""Behave steps for the Pylint launcher."""

from unittest.mock import patch

from behave import given, then, when
from behave.runner import Context

from bin import run_pylint


@given("Pylint reports exit status {status:d}")
def step_pylint_exit_status(context: Context, status: int) -> None:
    """Set the status to be returned by the simulated Pylint process.

    Example:
        >>> from types import SimpleNamespace
        >>> context = SimpleNamespace()
        >>> step_pylint_exit_status(context, 8)
        >>> context.pylint_status
        8
    """
    context.pylint_status = status


@when("the Pylint launcher runs")
def step_run_pylint_launcher(context: Context) -> None:
    """Run the launcher with a simulated Pylint process.

    Example:
        >>> from types import SimpleNamespace
        >>> context = SimpleNamespace(pylint_status=8)
        >>> step_run_pylint_launcher(context)
        >>> context.launcher_status
        8
    """
    with patch("bin.run_pylint.subprocess.run") as run:
        run.return_value.returncode = context.pylint_status
        context.launcher_status = run_pylint.main()


@then("the Pylint launcher returns exit status {status:d}")
def step_launcher_status(context: Context, status: int) -> None:
    """Check that the launcher returned the expected exit status.

    Example:
        >>> from types import SimpleNamespace
        >>> step_launcher_status(SimpleNamespace(launcher_status=8), 8)
    """
    assert context.launcher_status == status
