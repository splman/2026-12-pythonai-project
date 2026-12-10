"""Run Cosmic Ray mutation testing for the application package."""

import json
import os
import subprocess
import sys
import sysconfig
from pathlib import Path

ROOT_DIRECTORY = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT_DIRECTORY))

# pylint: disable=wrong-import-position
from bin._environment import require_virtual_environment  # noqa: E402

SESSION_DIRECTORY = ROOT_DIRECTORY / ".cosmic-ray"
SESSION_FILE = SESSION_DIRECTORY / "session.sqlite"
BASELINE_FILE = SESSION_DIRECTORY / "baseline.sqlite"
SESSION_CONFIG = SESSION_DIRECTORY / "cosmic-ray.toml"
COSMIC_RAY = Path(sysconfig.get_path("scripts")) / (
    "cosmic-ray.exe" if os.name == "nt" else "cosmic-ray"
)
CR_REPORT = Path(sysconfig.get_path("scripts")) / (
    "cr-report.exe" if os.name == "nt" else "cr-report"
)


def main() -> int:
    """Initialize, execute, and report a Cosmic Ray mutation session.

    Example:
        >>> callable(main)
        True
    """
    SESSION_DIRECTORY.mkdir(exist_ok=True)
    config_text = (ROOT_DIRECTORY / "cosmic-ray.toml").read_text(
        encoding="utf-8"
    )
    default_test_command = (
        'test-command = "python -m unittest discover -s tests"'
    )
    default_module_path = 'module-path = "src"'
    test_command = (
        f'"{Path(sys.executable).as_posix()}" -m unittest discover -s tests'
    )
    if (
        default_test_command not in config_text
        or default_module_path not in config_text
    ):
        raise ValueError("Cosmic Ray config is missing a required setting")
    SESSION_CONFIG.write_text(
        config_text.replace(
            default_test_command,
            f"test-command = {json.dumps(test_command)}",
        ).replace(
            default_module_path,
            f"module-path = {json.dumps((ROOT_DIRECTORY / 'src').as_posix())}",
        ),
        encoding="utf-8",
    )
    commands = [
        [
            str(COSMIC_RAY),
            "init",
            "--force",
            str(SESSION_CONFIG),
            str(SESSION_FILE),
        ],
        [
            str(COSMIC_RAY),
            "baseline",
            "--session-file",
            str(BASELINE_FILE),
            str(SESSION_CONFIG),
        ],
        [
            str(COSMIC_RAY),
            "exec",
            str(SESSION_CONFIG),
            str(SESSION_FILE),
        ],
        [str(CR_REPORT), str(SESSION_FILE)],
    ]
    for command in commands:
        result = subprocess.run(
            command,
            cwd=ROOT_DIRECTORY,
            check=False,
        )
        if result.returncode:
            return result.returncode
    return 0


if __name__ == "__main__":
    require_virtual_environment()
    raise SystemExit(main())
