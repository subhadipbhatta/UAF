#!/bin/bash
# Shell script to run Playwright UI + API Demo tests
# Usage: ./run_tests.sh [test_file]

export PYTHONPATH="$(cd "$(dirname "$0")/../../.." && pwd)/src"

cd "$(dirname "$0")"

if [ -z "$1" ]; then
    echo "Running all tests..."
    python -m pytest tests/ -v
else
    echo "Running test: $1"
    python -m pytest "$1" -v
fi
