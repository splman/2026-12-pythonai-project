"""Run all configured test suites for the Dragon project."""

import doctest
import re
import subprocess
import sys
from pathlib import Path

ROOT_DIRECTORY = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT_DIRECTORY))

# pylint: disable=wrong-import-position
from bin._environment import require_virtual_environment  # noqa: E402


def run_markdown_doctests() -> bool:
    """Run every pycon example in the README and documentation.

    Example:
        >>> callable(run_markdown_doctests)
        True
    """
    root = str(ROOT_DIRECTORY)
    if root not in sys.path:
        sys.path.insert(0, root)
    runner = doctest.DocTestRunner()
    parser = doctest.DocTestParser()
    documentation = [
        ROOT_DIRECTORY / "README.md",
        *sorted((ROOT_DIRECTORY / "docs").rglob("*.md")),
    ]

    for path in documentation:
        content = path.read_text(encoding="utf-8")
        blocks = list(
            re.finditer(
                r"(?ms)^```pycon[ \t]*\r?\n(.*?)^```[ \t]*$",
                content,
            )
        )
        if not blocks:
            continue
        examples = "\n".join(match.group(1) for match in blocks)
        line_number = content.count("\n", 0, blocks[0].start())
        test = parser.get_doctest(
            examples,
            {},
            str(path.relative_to(ROOT_DIRECTORY)),
            str(path),
            line_number,
        )
        runner.run(test)

    results = runner.summarize(verbose=True)
    return results.failed == 0


def run_command(arguments: list[str]) -> None:
    """Run a command and stop when it fails.

    :param arguments: Command and arguments to execute.
    :return: None.
    :raises subprocess.CalledProcessError: If the command returns a failure.

    Example:
        >>> callable(run_command)
        True
    """
    subprocess.run(
        arguments,
        cwd=ROOT_DIRECTORY,
        check=True,
    )


def main() -> int:
    """Run unit, source and Markdown doctests, and Behave tests.

    :return: Process exit code.

    Example:
        >>> callable(main)
        True
    """
    python_files = [
        *sorted((ROOT_DIRECTORY / "src").rglob("*.py")),
        *sorted((ROOT_DIRECTORY / "bin").rglob("*.py")),
        ROOT_DIRECTORY / "main.py",
    ]
    doctest_files = [
        str(path.relative_to(ROOT_DIRECTORY)) for path in python_files
    ]
    commands = [
        [sys.executable, "-m", "unittest", "discover", "-s", "tests", "-v"],
        [sys.executable, "-m", "doctest", *doctest_files],
        [sys.executable, "-m", "behave"],
    ]

    try:
        for command in commands[:2]:
            run_command(command)
    except subprocess.CalledProcessError as error:
        return error.returncode

    if not run_markdown_doctests():
        return 1

    try:
        run_command(commands[2])
    except subprocess.CalledProcessError as error:
        return error.returncode

    return 0


if __name__ == "__main__":
    require_virtual_environment()
    raise SystemExit(main())
