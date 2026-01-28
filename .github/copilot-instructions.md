# Copilot Instructions for Playwright MCP Server Test Generation

> **📚 Modular Instructions**: This document references modular instruction files located in `.github/instructions/` for better maintainability. See the [Module Index](#module-index) below for quick navigation.

## Module Index

The instructions have been modularized into the following files:

1. **[01-overview.md](instructions/01-overview.md)** - Overview, role, and required user inputs
2. **[02-workflow.md](instructions/02-workflow.md)** - Workflow pipeline and context management
3. **[03-project-setup.md](instructions/03-project-setup.md)** - Creating new projects and configuration files
4. **[04-e2e-browsing.md](instructions/04-e2e-browsing.md)** - E2E browsing steps and OTP handling
5. **[05-page-json.md](instructions/05-page-json.md)** - Page JSON creation, validation, and element mappings
6. **[06-page-objects.md](instructions/06-page-objects.md)** - Page object update rules and custom methods
7. **[07-bdd-generation.md](instructions/07-bdd-generation.md)** - Feature file and step definitions generation
8. **[08-examples.md](instructions/08-examples.md)** - Complete workflow examples
9. **[09-reference.md](instructions/09-reference.md)** - Framework rules, locator reference, MCP tools, and update procedures
10. **[10-test-debugging-and-fixing.md](instructions/10-test-debugging-and-fixing.md)** - Test debugging and fixing guide using framework practices
11. **[11-json-driven-best-practices.md](instructions/11-json-driven-best-practices.md)** - JSON-driven approach best practices and patterns

---

## Quick Start

For a complete understanding, read the modules in order (01-09). For specific topics, jump directly to the relevant module.

### Essential Reading Order

1. Start with **[01-overview.md](instructions/01-overview.md)** to understand the role and requirements
2. Review **[02-workflow.md](instructions/02-workflow.md)** for the complete workflow pipeline
3. Follow **[04-e2e-browsing.md](instructions/04-e2e-browsing.md)** for E2E browsing instructions
4. Use **[05-page-json.md](instructions/05-page-json.md)** for creating and validating page JSONs
5. Reference **[07-bdd-generation.md](instructions/07-bdd-generation.md)** for BDD artifact generation
6. Check **[08-examples.md](instructions/08-examples.md)** for complete examples
7. Use **[09-reference.md](instructions/09-reference.md)** as a quick reference guide
8. Consult **[10-test-debugging-and-fixing.md](instructions/10-test-debugging-and-fixing.md)** when fixing test failures
9. Follow **[11-json-driven-best-practices.md](instructions/11-json-driven-best-practices.md)** for JSON-driven approach guidelines

---

## Module Contents Summary

### 01-overview.md
- Overview and critical E2E browsing requirements
- Role definition and responsibilities
- Required user inputs and example prompts

### 02-workflow.md
- Complete workflow pipeline
- Context limitation handling strategies
- Progress tracking templates

### 03-project-setup.md
- Project directory structure
- All required configuration files (conftest.py, pytest.ini, config.ini, logger.ini, qa.ini)
- Complete file templates

### 04-e2e-browsing.md
- Browser session management
- E2E navigation steps
- OTP handling procedures
- DOM element scanning

### 05-page-json.md
- PageJsonManager utility usage
- Page JSON creation rules
- Element type to method mappings
- Validation rules and processes

### 06-page-objects.md
- Custom methods preservation
- Page JSON update process
- Safe update examples

### 07-bdd-generation.md
- Feature file generation
- POM generator execution
- Step definitions templates

### 08-examples.md
- Complete E2E workflow example
- Complete new project example
- Test execution commands

### 09-reference.md
- Framework rules
- Locator type reference
- MCP tools quick reference
- Page JSON update procedures

### 10-test-debugging-and-fixing.md
- Common test failure patterns and solutions
- Systematic test fixing workflow
- Wait actions and locator chaining fixes
- Timeout guidelines and best practices
- Error-to-fix mapping quick reference

### 11-json-driven-best-practices.md
- JSON-driven approach principles
- Correct vs incorrect patterns
- Migration guide from hardcoded to JSON-driven
- Common patterns and examples
- Verification checklist

---

## How to Use These Instructions

**For GitHub Copilot and Cursor IDE:**
- Both tools automatically read `.github/copilot-instructions.md`
- The modular structure allows easy navigation and maintenance
- Each module can be updated independently without affecting others

**For Developers:**
- Use the module index above to find specific topics quickly
- Read modules sequentially for complete understanding
- Reference specific modules when working on particular tasks

---

## Important Notes

- All modules are located in `.github/instructions/`
- The main file (this file) serves as an index and entry point
- Both Copilot and Cursor will read all instruction files automatically
- Keep module files focused on their specific topics for maintainability

---

*Last Updated: Instructions modularized for better maintainability*
