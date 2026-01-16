@echo off
REM Run Playwright BDD Tests on Windows

echo ========================================
echo Playwright BDD Test Runner
echo ========================================

REM Set PYTHONPATH to framework src directory
set "PYTHONPATH=%~dp0..\..\..\"
echo PYTHONPATH set to: %PYTHONPATH%

REM Run tests based on argument
if "%1"=="all" (
    echo Running all tests...
    pytest tests/ -v
) else if "%1"=="login" (
    echo Running login tests...
    pytest tests/step_defs/test_login_steps.py -v
) else if "%1"=="api" (
    echo Running API tests...
    pytest tests/step_defs/test_api_steps.py -v
) else if "%1"=="integration" (
    echo Running integration tests...
    pytest tests/step_defs/test_integration_steps.py -v
) else if "%1"=="smoke" (
    echo Running smoke tests...
    pytest -m smoke -v
) else if "%1"=="report" (
    echo Running tests with HTML report...
    pytest tests/ -v --html=reports/report.html --self-contained-html
) else if "%1"=="parallel" (
    echo Running tests in parallel...
    pytest tests/ -v -n auto
) else if "%1"=="debug" (
    echo Running tests in debug mode...
    pytest tests/ -v -s --log-cli-level=DEBUG
) else (
    echo Usage: run_tests.bat {all^|login^|api^|integration^|smoke^|report^|parallel^|debug}
    echo.
    echo Options:
    echo   all         - Run all tests
    echo   login       - Run login feature tests
    echo   api         - Run API feature tests
    echo   integration - Run integration feature tests
    echo   smoke       - Run smoke tests
    echo   report      - Run all tests and generate HTML report
    echo   parallel    - Run tests in parallel
    echo   debug       - Run tests with debug logging
    exit /b 1
)

echo ========================================
echo Test execution completed!
echo ========================================
