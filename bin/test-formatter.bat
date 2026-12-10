@echo off
set "PYTHON=%~dp0..\.venv\Scripts\python.exe"
"%PYTHON%" --version >nul 2>&1
if errorlevel 1 set "PYTHON=python"
"%PYTHON%" "%~dp0test_formatter.py"
exit /b %errorlevel%
