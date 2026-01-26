# HCSC Playwright-BDD Framework MCP Server

A FastMCP server providing agentic tools for test automation with self-correcting capabilities and parallel execution support.

## 🚀 Features

- **Self-Correcting Tools**: Automatic error detection and recovery
- **Parallel Execution**: Pipeline orchestrator for horizontal workflows
- **Playwright Integration**: Uses PlaywrightManager singleton for browser automation
- **BDD Support**: Generate feature files, scenarios, and step definitions
- **Code Generation**: Auto-generate Page Objects, API Objects from live DOM

## 📁 Project Structure

```
src/mcp_server/
├── __init__.py           # FastMCP initialization
├── server.py             # Main entry point
├── pipeline.py           # Parallel orchestration
├── tools_requirements.py # BDD generation tools
├── tools_browser.py      # Browser & DOM tools
├── tools_generator.py    # Code generation tools
├── tools_config.py       # Configuration tools
└── utils/
    └── __init__.py       # Auto-correction utilities
```

## 🛠️ Available Tools

### 📝 Requirements & BDD Tools

| Tool | Description |
|------|-------------|
| `parse_user_story` | Extract Gherkin-ready requirements from user story text |
| `build_scenario` | Build BDD scenarios with Given/When/Then steps |
| `generate_feature_file` | Generate complete .feature files |
| `list_existing_features` | List all feature files in project |
| `parse_feature_file` | Parse existing feature file structure |

### 🌐 Live Browser & DOM Tools

| Tool | Description |
|------|-------------|
| `start_browser_session` | Start/reuse Playwright browser session |
| `stop_browser_session` | Stop browser session |
| `get_browser_status` | Check browser status |
| `navigate_to_url` | Navigate to URL |
| `scan_dom_elements` | Extract interactive elements with selectors |
| `generate_optimized_selector` | Generate robust selectors for elements |
| `start_network_recording` | Record network traffic |
| `stop_network_recording` | Stop recording and get API endpoints |
| `take_screenshot` | Capture page or element screenshot |
| `interact_with_element` | Perform actions (click, fill, etc.) |

### ⚙️ Code & Artifact Generators

| Tool | Description |
|------|-------------|
| `generate_page_model_json` | Create page model JSON file |
| `list_page_model_jsons` | List existing page JSONs |
| `run_pom_generator` | Generate Page Object classes |
| `list_page_objects` | List generated Page Objects |
| `generate_api_object` | Scaffold API object wrapper class |
| `generate_step_definitions` | Auto-generate pytest-bdd steps |
| `list_step_definitions` | List step definition files |

### ✅ Validation & Configuration

| Tool | Description |
|------|-------------|
| `read_config` | Read INI configuration |
| `write_config` | Write configuration values |
| `switch_environment` | Switch active environment |
| `get_current_environment` | Get current environment settings |
| `validate_code_quality` | Run linters (flake8, pylint) |
| `validate_page_json` | Validate page model JSON |
| `validate_feature_file` | Validate Gherkin syntax |
| `get_project_structure` | Get project directory overview |
| `initialize_project_structure` | Create project directories |

## 🔄 Auto-Correction System

Tools are decorated with `@auto_correct` to automatically:

1. **Classify errors**: Detect error types (browser_not_started, timeout, element_not_found, etc.)
2. **Apply corrections**: Execute correction strategies
3. **Retry with backoff**: Exponential backoff between retries

```python
@mcp.tool()
@auto_correct(
    max_retries=3,
    corrections={
        "browser_not_started": lambda **kw: start_browser_session(),
        "timeout": lambda **kw: {"action": "retry", "timeout": kw.get("timeout", 30000) * 2}
    }
)
def navigate_to_url(url: str, timeout: int = 30000):
    # Tool logic...
```

## 🔀 Pipeline Orchestrator

Execute multiple tools in parallel with automatic dependency resolution:

```python
from mcp_server.pipeline import PipelineOrchestrator

pipeline = PipelineOrchestrator(max_workers=4)

# Add independent tasks (run in parallel)
pipeline.add_task("parse_story", parse_user_story, {"user_story": "..."})
pipeline.add_task("start_browser", start_browser_session, {"headless": True})

# Add dependent tasks (run after dependencies complete)
pipeline.add_task("navigate", navigate_to_url, 
                  {"url": "https://example.com"},
                  depends_on=["start_browser"])

# Execute pipeline
results = pipeline.execute()
```

### Pre-built Pipelines

```python
from mcp_server.pipeline import create_ui_test_pipeline, create_api_test_pipeline

# UI Test Generation Pipeline
pipeline = create_ui_test_pipeline(
    user_story="As a user, I want to login...",
    target_url="https://app.example.com/login",
    page_name="LoginPage"
)
results = pipeline.execute()

# API Test Generation Pipeline  
pipeline = create_api_test_pipeline(
    api_name="UserAPI",
    base_path="/api/v1/users",
    target_url="https://app.example.com"
)
results = pipeline.execute()
```

## 🚀 Usage

### Running the MCP Server

```bash
# Direct execution
python -m mcp_server.server

# With MCP Inspector (for development)
mcp dev src/mcp_server/server.py
```

### MCP Client Configuration

Add to your MCP client settings (e.g., Claude Desktop):

```json
{
  "mcpServers": {
    "hcsc-playwright": {
      "command": "python",
      "args": ["-m", "mcp_server.server"],
      "cwd": "/path/to/hcsc_simplified/src"
    }
  }
}
```

## 📋 Example Workflows

### UI Test Generation Flow

```
User Story → parse_user_story → suggested_scenarios
                                        ↓
Browser → start_browser → navigate → scan_dom → generate_page_json
                                                        ↓
                                                run_pom_generator → PageObject.py
                                        ↓
suggested_scenarios → generate_feature_file → generate_step_definitions
```

### API Test Generation Flow

```
Browser → start_browser → start_network_recording
                ↓
         navigate (interact with app)
                ↓
         stop_network_recording → api_endpoints_discovered
                                        ↓
                                 generate_api_object → UserAPI.py
```

## 🔧 Requirements

```
fastmcp>=0.1.0
playwright>=1.40.0
pytest-bdd>=7.0.0
```

## 📖 Integration with Existing Framework

This MCP server integrates with:

- **PlaywrightManager**: `src/collab/ui/utils/playwright_manager.py`
- **POM Generator**: `src/collab/ui/utils/pom_generator/auto_pom_generator_playwright.py`
- **ConfigReader**: `src/collab/core/utils/config_reader.py`
- **Page JSON Format**: `src/projects/project_playwright_bdd/pagejsons_playwright/`

## 📝 License

Internal use only - HCSC

## 👥 Contributors

- Framework Team
