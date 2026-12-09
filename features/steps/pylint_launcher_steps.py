# pylint: disable=missing-module-docstring,missing-function-docstring

from unittest.mock import patch

from behave import given, then, when
from behave.runner import Context

from bin import run_pylint


@given("Pylint reports exit status {status:d}")
def step_pylint_exit_status(context: Context, status: int) -> None:
    context.pylint_status = status


@when("the Pylint launcher runs")
def step_run_pylint_launcher(context: Context) -> None:
    with patch("bin.run_pylint.subprocess.run") as run:
        run.return_value.returncode = context.pylint_status
        context.launcher_status = run_pylint.main()


@then("the Pylint launcher returns exit status {status:d}")
def step_launcher_status(context: Context, status: int) -> None:
    assert context.launcher_status == status
