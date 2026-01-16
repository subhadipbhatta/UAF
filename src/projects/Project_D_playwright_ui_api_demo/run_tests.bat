@echo off
REM Batch script to run Playwright UI + API Demo tests
REM Usage: run_tests.bat [test_file]

set PYTHONPATH=C:\Users\PawanKumarSingh\hcsc_simplified\src

cd /d "%~dp0"

if "%1"=="" (
    echo Running all tests...
    python -m pytest tests/ -v
) else (
    echo Running test: %1
    python -m pytest %1 -v
)

pause
