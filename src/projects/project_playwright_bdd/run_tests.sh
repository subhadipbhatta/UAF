#!/bin/bash
# Run Playwright BDD Tests on Linux/Mac

# Colors for output
GREEN='\033[0;32m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

echo -e "${BLUE}========================================${NC}"
echo -e "${BLUE}Playwright BDD Test Runner${NC}"
echo -e "${BLUE}========================================${NC}"

# Set PYTHONPATH
export PYTHONPATH="$(cd ../../.. && pwd)"
echo -e "${GREEN}PYTHONPATH set to: $PYTHONPATH${NC}"

# Run tests based on argument
case "$1" in
    "all")
        echo -e "${GREEN}Running all tests...${NC}"
        pytest tests/ -v
        ;;
    "login")
        echo -e "${GREEN}Running login tests...${NC}"
        pytest tests/step_defs/test_login_steps.py -v
        ;;
    "api")
        echo -e "${GREEN}Running API tests...${NC}"
        pytest tests/step_defs/test_api_steps.py -v
        ;;
    "integration")
        echo -e "${GREEN}Running integration tests...${NC}"
        pytest tests/step_defs/test_integration_steps.py -v
        ;;
    "smoke")
        echo -e "${GREEN}Running smoke tests...${NC}"
        pytest -m smoke -v
        ;;
    "report")
        echo -e "${GREEN}Running tests with HTML report...${NC}"
        pytest tests/ -v --html=reports/report.html --self-contained-html
        ;;
    *)
        echo "Usage: ./run_tests.sh {all|login|api|integration|smoke|report}"
        echo ""
        echo "Options:"
        echo "  all         - Run all tests"
        echo "  login       - Run login feature tests"
        echo "  api         - Run API feature tests"
        echo "  integration - Run integration feature tests"
        echo "  smoke       - Run smoke tests"
        echo "  report      - Run all tests and generate HTML report"
        exit 1
        ;;
esac

echo -e "${BLUE}========================================${NC}"
echo -e "${GREEN}Test execution completed!${NC}"
echo -e "${BLUE}========================================${NC}"
