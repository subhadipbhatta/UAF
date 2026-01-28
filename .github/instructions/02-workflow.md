# Workflow Pipeline and Context Management

## Workflow Pipeline

```
User Scenario → Verify MCP Server → Parse Project Path → Create Project Structure (if new) 
    → Start Browser (via MCP) → Navigate to URL (via MCP) → Browse E2E (via MCP tools) 
    → Scan DOM Elements (via mcp_playwright_browser_snapshot) → Generate/Update Page JSON 
    → Generate Feature File → Run POM Generator → Generate Step Definitions → Run Tests
```

**⚠️ CRITICAL: MCP Server Verification is the FIRST step**

Before starting any workflow:
1. Verify Playwright MCP Server is installed (see [00-mcp-server-setup.md](00-mcp-server-setup.md))
2. Confirm MCP tools are available (`mcp_playwright_browser_navigate`, `mcp_playwright_browser_snapshot`, etc.)
3. If MCP server is not available, STOP and install it first

---

## ⚠️ CRITICAL: Handling Context Limitations During Workflow

**When running out of context during test generation, you MUST follow this continuation strategy:**

### The Problem

During E2E browsing sessions with complex applications (e.g., Salesforce, large enterprise systems), you may need to offload/save intermediate artifacts (page JSONs, partial feature file) to conserve context before completing all user steps.

### ❌ WRONG Approach - DO NOT DO THIS:

```
1. Browse 50% of user steps
2. Save partial page JSONs
3. Save partial feature file
4. JUMP to running tests ❌ (INCOMPLETE WORKFLOW)
```

### ✅ CORRECT Approach - Follow This Pattern:

**When context is running low and you've saved partial artifacts:**

1. **ACKNOWLEDGE the saved progress**
   - "Saved X page JSONs for pages browsed so far"
   - "Created partial feature file with Y steps"

2. **RESUME E2E browsing for remaining user steps**
   - Continue from where you left off in the user's step list
   - Navigate through remaining pages
   - Capture all remaining page elements
   - Take snapshots of each new page visited

3. **Complete all remaining Page JSON files**
   - Create JSON files for ALL remaining pages visited
   - Validate element methods against framework standards
   - Use PageJsonManager if updating existing files

4. **Complete the Feature File**
   - Add remaining BDD scenarios/steps
   - Ensure all user steps are covered
   - Follow proper Given/When/Then structure

5. **Run POM Generator**
   - Generate page objects for ALL page JSONs
   - Validate generation completed successfully

6. **Complete Step Definitions**
   - Implement ALL step definitions for the complete feature file
   - Import all required page objects
   - Add proper error handling and logging

7. **THEN Run Tests**
   - Only after ALL artifacts are complete
   - Run from src directory
   - Provide test execution summary

### Context Management Strategy

```python
# Example workflow when context is limited:

# Phase 1: Initial browsing (context available)
- Browse user steps 1-10
- Save page JSONs for pages 1-5
- Save partial feature file
- PAUSE and check context

# Phase 2: Resume and complete (after context recovered)
- RESUME browsing user steps 11-23
- Create page JSONs for pages 6-10  ✅
- COMPLETE feature file with all steps  ✅
- Run POM generator for ALL pages  ✅
- COMPLETE step definitions file  ✅
- Run tests  ✅
```

### Key Rules for Context Management

| Rule | Description | Why It Matters |
|------|-------------|----------------|
| **Never Jump to Tests** | Don't skip to test execution if workflow is incomplete | Tests will fail with missing page objects/steps |
| **Resume E2E Browsing** | Always complete browsing all user steps | Page JSONs need actual browser data |
| **Complete All Artifacts** | Generate ALL page JSONs, page objects, steps before testing | Framework requires complete set |
| **Track Progress Explicitly** | Note which steps are browsed vs remaining | Clear continuation point |
| **Validate Completeness** | Check all user steps covered before running tests | Ensures no gaps |

### Progress Tracking Template

Use this format when pausing mid-workflow:

```markdown
## Current Progress:
✅ E2E Browsed: Steps 1-10 (out of 23)
✅ Page JSONs Created: 5 files (login, accounts, record_type, new_account, detail)
⏸️ Remaining Steps: 11-23
⏸️ Pending Page JSONs: care_plan_creation, care_activities, dashboard, search
⏸️ Feature File: Partial (needs completion)
⏸️ Step Definitions: Not started
⏸️ POM Generation: Not started
⏸️ Tests: Not started

## Next Actions:
1. Resume E2E browsing from step 11
2. Complete all remaining page JSONs
3. Complete feature file
4. Run POM generator
5. Complete step definitions
6. Run tests
```

### When to Pause and Resume

**Pause and save progress when:**
- Context usage > 85%
- After completing a logical workflow section (e.g., all browsing for one feature)
- After generating initial page JSONs but before feature file completion

**Resume by:**
1. Reviewing saved artifacts (page JSONs, partial feature)
2. Identifying remaining user steps not yet browsed
3. Continuing E2E browsing from the next unbrowsed step
4. Completing all remaining artifacts
5. Running tests only after everything is complete
