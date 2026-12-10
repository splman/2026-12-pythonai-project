@echo off
set "PYTHON=%~dp0..\.venv\Scripts\python.exe"
if not exist "%PYTHON%" (
    echo A project virtual environment is required. Create .venv first. 1>&2
    exit /b 1
)
"%PYTHON%" "%~dp0test_formatter.py"
exit /b %errorlevel%
