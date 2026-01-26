"""
Validation & Configuration Tools
================================

Tools for:
- Config Manager: Read/write INI configuration
- Environment Switcher: Switch between environments
- Code Quality Validator: Lint and validate code
- Page JSON Validator: Validate page model JSON structure
"""

import os
import re
import json
import subprocess
from typing import Optional, List, Dict, Any
from configparser import ConfigParser

from mcp_server import mcp, DEFAULT_PROJECT_PATH, SRC_PATH
from mcp_server.utils import auto_correct


# ═══════════════════════════════════════════════════════════════════════════
# CONFIG MANAGER
# ═══════════════════════════════════════════════════════════════════════════

@mcp.tool()
@auto_correct(
    max_retries=2,
    corrections={
        "file_not_found": lambda **kw: {"action": "create_config", "message": "Config file not found, creating default"}
    }
)
def read_config(
    section: Optional[str] = None,
    key: Optional[str] = None,
    config_file: str = "config.ini",
    project_path: Optional[str] = None
) -> Dict[str, Any]:
    """
    Read configuration from INI file.
    
    Args:
        section: Specific section to read (None for all)
        key: Specific key within section (requires section)
        config_file: Config file name
        project_path: Custom project path
        
    Returns:
        Configuration values
    """
    proj_path = project_path or DEFAULT_PROJECT_PATH
    config_path = os.path.join(proj_path, "configuration", config_file)
    
    if not os.path.exists(config_path):
        return {
            "error": f"Config file not found: {config_path}",
            "suggestion": "Use write_config to create a configuration file"
        }
    
    config = ConfigParser()
    config.read(config_path)
    
    result = {
        "config_file": config_path,
        "sections": list(config.sections()),
        "data": {}
    }
    
    if section and key:
        # Get specific value
        if config.has_option(section, key):
            result["value"] = config.get(section, key)
            result["section"] = section
            result["key"] = key
        else:
            result["error"] = f"Key '{key}' not found in section '{section}'"
    elif section:
        # Get entire section
        if config.has_section(section):
            result["data"][section] = dict(config[section])
        else:
            result["error"] = f"Section '{section}' not found"
            result["available_sections"] = list(config.sections())
    else:
        # Get all sections
        for sec in config.sections():
            result["data"][sec] = dict(config[sec])
    
    return result


@mcp.tool()
def write_config(
    section: str,
    key: str,
    value: str,
    config_file: str = "config.ini",
    project_path: Optional[str] = None,
    create_if_missing: bool = True
) -> Dict[str, Any]:
    """
    Write configuration to INI file.
    
    Args:
        section: Section name
        key: Configuration key
        value: Configuration value
        config_file: Config file name
        project_path: Custom project path
        create_if_missing: Create file if it doesn't exist
        
    Returns:
        Operation result
    """
    proj_path = project_path or DEFAULT_PROJECT_PATH
    config_dir = os.path.join(proj_path, "configuration")
    os.makedirs(config_dir, exist_ok=True)
    config_path = os.path.join(config_dir, config_file)
    
    config = ConfigParser()
    
    if os.path.exists(config_path):
        config.read(config_path)
    elif not create_if_missing:
        return {"error": f"Config file not found: {config_path}"}
    
    # Add section if doesn't exist
    if not config.has_section(section):
        config.add_section(section)
    
    # Store previous value
    previous_value = config.get(section, key) if config.has_option(section, key) else None
    
    # Set new value
    config.set(section, key, value)
    
    # Write file
    with open(config_path, "w", encoding="utf-8") as f:
        config.write(f)
    
    return {
        "status": "success",
        "config_file": config_path,
        "section": section,
        "key": key,
        "value": value,
        "previous_value": previous_value,
        "created_file": not os.path.exists(config_path)
    }


@mcp.tool()
def switch_environment(
    environment: str,
    config_file: str = "config.ini",
    project_path: Optional[str] = None
) -> Dict[str, Any]:
    """
    Switch the active environment in configuration.
    
    Common environments: dev, qa, staging, prod
    
    Args:
        environment: Target environment name
        config_file: Config file name
        project_path: Custom project path
        
    Returns:
        Environment switch result with active settings
    """
    proj_path = project_path or DEFAULT_PROJECT_PATH
    config_path = os.path.join(proj_path, "configuration", config_file)
    
    if not os.path.exists(config_path):
        return {"error": f"Config file not found: {config_path}"}
    
    config = ConfigParser()
    config.read(config_path)
    
    # Check if environment section exists
    env_section = f"environment.{environment}"
    if not config.has_section(env_section) and not config.has_section(environment):
        available_envs = [s for s in config.sections() if s.startswith("environment.") or s in ["dev", "qa", "staging", "prod"]]
        return {
            "error": f"Environment '{environment}' not found",
            "available_environments": available_envs
        }
    
    # Update active environment
    if not config.has_section("settings"):
        config.add_section("settings")
    
    previous_env = config.get("settings", "active_environment") if config.has_option("settings", "active_environment") else None
    config.set("settings", "active_environment", environment)
    
    # Write file
    with open(config_path, "w", encoding="utf-8") as f:
        config.write(f)
    
    # Get environment-specific settings
    env_section_name = env_section if config.has_section(env_section) else environment
    env_settings = dict(config[env_section_name]) if config.has_section(env_section_name) else {}
    
    return {
        "status": "success",
        "environment": environment,
        "previous_environment": previous_env,
        "environment_settings": env_settings,
        "config_file": config_path
    }


@mcp.tool()
def get_current_environment(
    config_file: str = "config.ini",
    project_path: Optional[str] = None
) -> Dict[str, Any]:
    """
    Get the current active environment and its settings.
    
    Args:
        config_file: Config file name
        project_path: Custom project path
        
    Returns:
        Current environment info
    """
    proj_path = project_path or DEFAULT_PROJECT_PATH
    config_path = os.path.join(proj_path, "configuration", config_file)
    
    if not os.path.exists(config_path):
        return {"error": f"Config file not found: {config_path}"}
    
    config = ConfigParser()
    config.read(config_path)
    
    active_env = config.get("settings", "active_environment") if config.has_option("settings", "active_environment") else "default"
    
    # Get environment settings
    env_section = f"environment.{active_env}"
    if config.has_section(env_section):
        env_settings = dict(config[env_section])
    elif config.has_section(active_env):
        env_settings = dict(config[active_env])
    else:
        env_settings = {}
    
    return {
        "active_environment": active_env,
        "settings": env_settings,
        "config_file": config_path
    }


# ═══════════════════════════════════════════════════════════════════════════
# CODE QUALITY VALIDATORS
# ═══════════════════════════════════════════════════════════════════════════

@mcp.tool()
def validate_code_quality(
    file_path: str,
    checks: Optional[List[str]] = None,
    project_path: Optional[str] = None
) -> Dict[str, Any]:
    """
    Validate Python code quality using various linters.
    
    Args:
        file_path: Path to file or directory to check
        checks: List of checks to run (flake8, pylint, mypy, black)
        project_path: Custom project path
        
    Returns:
        Validation results from each checker
    """
    proj_path = project_path or DEFAULT_PROJECT_PATH
    
    # Resolve path
    if not os.path.isabs(file_path):
        file_path = os.path.join(proj_path, file_path)
    
    if not os.path.exists(file_path):
        return {"error": f"File not found: {file_path}"}
    
    # Default checks
    if not checks:
        checks = ["syntax", "flake8"]
    
    results = {
        "file_path": file_path,
        "checks": {},
        "summary": {
            "total_issues": 0,
            "errors": 0,
            "warnings": 0
        }
    }
    
    for check in checks:
        if check == "syntax":
            # Basic syntax check
            result = run_syntax_check(file_path)
            results["checks"]["syntax"] = result
            if not result.get("valid", False):
                results["summary"]["errors"] += 1
                results["summary"]["total_issues"] += 1
                
        elif check == "flake8":
            result = run_flake8(file_path)
            results["checks"]["flake8"] = result
            results["summary"]["total_issues"] += result.get("issue_count", 0)
            
        elif check == "pylint":
            result = run_pylint(file_path)
            results["checks"]["pylint"] = result
            results["summary"]["total_issues"] += result.get("issue_count", 0)
            
        elif check == "black":
            result = run_black_check(file_path)
            results["checks"]["black"] = result
            if not result.get("formatted", False):
                results["summary"]["warnings"] += 1
    
    results["summary"]["passed"] = results["summary"]["errors"] == 0
    
    return results


def run_syntax_check(file_path: str) -> Dict[str, Any]:
    """Check Python syntax validity."""
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            source = f.read()
        
        compile(source, file_path, "exec")
        
        return {"valid": True, "message": "Syntax is valid"}
    except SyntaxError as e:
        return {
            "valid": False,
            "error": str(e),
            "line": e.lineno,
            "offset": e.offset
        }


def run_flake8(file_path: str) -> Dict[str, Any]:
    """Run flake8 linter."""
    try:
        result = subprocess.run(
            ["python", "-m", "flake8", "--max-line-length=120", file_path],
            capture_output=True,
            text=True,
            timeout=30
        )
        
        issues = []
        for line in result.stdout.strip().split("\n"):
            if line:
                # Parse flake8 output: file:line:col: code message
                match = re.match(r"(.+):(\d+):(\d+):\s*(\w+)\s+(.+)", line)
                if match:
                    issues.append({
                        "file": match.group(1),
                        "line": int(match.group(2)),
                        "column": int(match.group(3)),
                        "code": match.group(4),
                        "message": match.group(5)
                    })
        
        return {
            "success": result.returncode == 0,
            "issues": issues,
            "issue_count": len(issues)
        }
    except Exception as e:
        return {"error": str(e)}


def run_pylint(file_path: str) -> Dict[str, Any]:
    """Run pylint linter."""
    try:
        result = subprocess.run(
            ["python", "-m", "pylint", "--output-format=json", file_path],
            capture_output=True,
            text=True,
            timeout=60
        )
        
        issues = []
        if result.stdout:
            try:
                issues = json.loads(result.stdout)
            except json.JSONDecodeError:
                pass
        
        return {
            "success": result.returncode == 0,
            "issues": issues[:20],  # Limit output
            "issue_count": len(issues),
            "score": extract_pylint_score(result.stderr)
        }
    except Exception as e:
        return {"error": str(e)}


def extract_pylint_score(stderr: str) -> Optional[float]:
    """Extract pylint score from output."""
    match = re.search(r"Your code has been rated at ([\d.]+)/10", stderr)
    return float(match.group(1)) if match else None


def run_black_check(file_path: str) -> Dict[str, Any]:
    """Check if file is formatted with black."""
    try:
        result = subprocess.run(
            ["python", "-m", "black", "--check", "--quiet", file_path],
            capture_output=True,
            text=True,
            timeout=30
        )
        
        return {
            "formatted": result.returncode == 0,
            "message": "File is properly formatted" if result.returncode == 0 else "File needs formatting"
        }
    except Exception as e:
        return {"error": str(e)}


# ═══════════════════════════════════════════════════════════════════════════
# PAGE JSON VALIDATOR
# ═══════════════════════════════════════════════════════════════════════════

@mcp.tool()
def validate_page_json(
    json_file: str,
    project_path: Optional[str] = None,
    strict: bool = False
) -> Dict[str, Any]:
    """
    Validate a page model JSON file against framework schema.
    
    Args:
        json_file: Page JSON file name or path
        project_path: Custom project path
        strict: Enable strict validation (all fields required)
        
    Returns:
        Validation results with errors and warnings
    """
    proj_path = project_path or DEFAULT_PROJECT_PATH
    
    # Resolve path
    if not os.path.isabs(json_file):
        json_file = os.path.join(proj_path, "pagejsons_playwright", json_file)
    
    if not os.path.exists(json_file):
        return {"error": f"File not found: {json_file}"}
    
    # Load JSON
    try:
        with open(json_file, "r", encoding="utf-8") as f:
            data = json.load(f)
    except json.JSONDecodeError as e:
        return {
            "valid": False,
            "error": f"Invalid JSON: {e}",
            "line": e.lineno,
            "column": e.colno
        }
    
    errors = []
    warnings = []
    
    # Validate structure
    if "page_name" not in data:
        errors.append("Missing required field: page_name")
    
    if "elements" not in data:
        errors.append("Missing required field: elements")
    elif not isinstance(data["elements"], dict):
        errors.append("'elements' must be an object/dictionary")
    else:
        # Validate each element
        valid_locator_types = [
            "id", "css", "xpath", "text", "role", "label",
            "placeholder", "alt_text", "title", "test_id",
            "shadow", "pierce"
        ]
        
        for elem_name, elem_def in data["elements"].items():
            if not isinstance(elem_def, dict):
                errors.append(f"Element '{elem_name}' must be an object")
                continue
            
            # Check locator_type
            if "locator_type" not in elem_def:
                if strict:
                    errors.append(f"Element '{elem_name}': Missing locator_type")
                else:
                    warnings.append(f"Element '{elem_name}': Missing locator_type, will default to 'css'")
            elif elem_def["locator_type"] not in valid_locator_types:
                warnings.append(f"Element '{elem_name}': Unknown locator_type '{elem_def['locator_type']}'")
            
            # Check locator_value
            if "locator_value" not in elem_def:
                errors.append(f"Element '{elem_name}': Missing locator_value")
            elif not elem_def["locator_value"]:
                errors.append(f"Element '{elem_name}': Empty locator_value")
    
    return {
        "valid": len(errors) == 0,
        "file": json_file,
        "errors": errors,
        "warnings": warnings,
        "error_count": len(errors),
        "warning_count": len(warnings),
        "element_count": len(data.get("elements", {})),
        "page_name": data.get("page_name")
    }


@mcp.tool()
def validate_feature_file(
    feature_file: str,
    project_path: Optional[str] = None
) -> Dict[str, Any]:
    """
    Validate a Gherkin feature file syntax.
    
    Args:
        feature_file: Feature file name or path
        project_path: Custom project path
        
    Returns:
        Validation results
    """
    proj_path = project_path or DEFAULT_PROJECT_PATH
    
    # Resolve path
    if not os.path.isabs(feature_file):
        feature_file = os.path.join(proj_path, "features", feature_file)
    
    if not os.path.exists(feature_file):
        return {"error": f"File not found: {feature_file}"}
    
    with open(feature_file, "r", encoding="utf-8") as f:
        content = f.read()
    
    errors = []
    warnings = []
    
    # Check for Feature keyword
    if not re.search(r"^\s*Feature:", content, re.MULTILINE):
        errors.append("Missing 'Feature:' keyword")
    
    # Check for at least one Scenario
    if not re.search(r"^\s*Scenario(?:\s+Outline)?:", content, re.MULTILINE):
        errors.append("No scenarios found")
    
    # Check for proper Given/When/Then structure
    scenarios = re.split(r"Scenario(?:\s+Outline)?:", content)[1:]  # Skip before first scenario
    
    for i, scenario in enumerate(scenarios, 1):
        scenario_name = scenario.split("\n")[0].strip()
        
        has_given = re.search(r"^\s+Given\s+", scenario, re.MULTILINE)
        has_when = re.search(r"^\s+When\s+", scenario, re.MULTILINE)
        has_then = re.search(r"^\s+Then\s+", scenario, re.MULTILINE)
        
        if not has_given:
            warnings.append(f"Scenario {i} '{scenario_name}': Missing 'Given' step")
        if not has_when:
            warnings.append(f"Scenario {i} '{scenario_name}': Missing 'When' step")
        if not has_then:
            warnings.append(f"Scenario {i} '{scenario_name}': Missing 'Then' step")
        
        # Check Scenario Outline has Examples
        if "Outline" in content and "<" in scenario:
            if not re.search(r"^\s+Examples:", scenario, re.MULTILINE):
                errors.append(f"Scenario Outline {i} '{scenario_name}': Missing 'Examples:' section")
    
    return {
        "valid": len(errors) == 0,
        "file": feature_file,
        "errors": errors,
        "warnings": warnings,
        "error_count": len(errors),
        "warning_count": len(warnings),
        "scenario_count": len(scenarios)
    }


# ═══════════════════════════════════════════════════════════════════════════
# PROJECT STRUCTURE TOOLS
# ═══════════════════════════════════════════════════════════════════════════

@mcp.tool()
def get_project_structure(project_path: Optional[str] = None) -> Dict[str, Any]:
    """
    Get the current project structure with file counts.
    
    Args:
        project_path: Custom project path
        
    Returns:
        Project structure overview
    """
    proj_path = project_path or DEFAULT_PROJECT_PATH
    
    if not os.path.exists(proj_path):
        return {"error": f"Project path not found: {proj_path}"}
    
    structure = {
        "project_path": proj_path,
        "directories": {},
        "summary": {
            "feature_files": 0,
            "page_jsons": 0,
            "page_objects": 0,
            "api_objects": 0,
            "step_definitions": 0,
            "config_files": 0
        }
    }
    
    # Scan key directories
    directories_to_scan = [
        ("features", "feature_files", ".feature"),
        ("pagejsons_playwright", "page_jsons", ".json"),
        ("pageobjects", "page_objects", ".py"),
        ("api_objects", "api_objects", ".py"),
        ("tests/step_defs", "step_definitions", ".py"),
        ("configuration", "config_files", ".ini")
    ]
    
    for dir_name, summary_key, extension in directories_to_scan:
        dir_path = os.path.join(proj_path, dir_name)
        
        if os.path.exists(dir_path):
            files = [f for f in os.listdir(dir_path) if f.endswith(extension)]
            structure["directories"][dir_name] = {
                "path": dir_path,
                "files": files,
                "count": len(files)
            }
            structure["summary"][summary_key] = len(files)
        else:
            structure["directories"][dir_name] = {
                "path": dir_path,
                "exists": False
            }
    
    return structure


@mcp.tool()
def initialize_project_structure(project_path: Optional[str] = None) -> Dict[str, Any]:
    """
    Initialize the project directory structure if not exists.
    
    Args:
        project_path: Custom project path
        
    Returns:
        Created directories
    """
    proj_path = project_path or DEFAULT_PROJECT_PATH
    
    directories = [
        "features",
        "pagejsons_playwright",
        "pageobjects",
        "api_objects",
        "tests",
        "tests/step_defs",
        "configuration",
        "reports",
        "reports/screenshots"
    ]
    
    created = []
    existed = []
    
    for dir_name in directories:
        dir_path = os.path.join(proj_path, dir_name)
        
        if os.path.exists(dir_path):
            existed.append(dir_name)
        else:
            os.makedirs(dir_path, exist_ok=True)
            created.append(dir_name)
    
    # Create __init__.py files
    init_dirs = ["tests", "tests/step_defs", "pageobjects", "api_objects"]
    for dir_name in init_dirs:
        init_path = os.path.join(proj_path, dir_name, "__init__.py")
        if not os.path.exists(init_path):
            with open(init_path, "w") as f:
                f.write("")
    
    return {
        "project_path": proj_path,
        "created_directories": created,
        "existing_directories": existed,
        "status": "initialized"
    }
