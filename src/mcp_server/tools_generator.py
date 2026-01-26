"""
Code & Artifact Generators
==========================

Tools for:
- Page Model Generator: Create page JSON and POM classes
- API Object Generator: Scaffold API object wrappers
- Step Definition Generator: Auto-generate pytest-bdd step implementations
"""

import os
import re
import json
import subprocess
from typing import Optional, List, Dict, Any
from datetime import datetime

from mcp_server import mcp, DEFAULT_PROJECT_PATH, SRC_PATH
from mcp_server.utils import auto_correct


# ═══════════════════════════════════════════════════════════════════════════
# PAGE MODEL JSON GENERATOR
# ═══════════════════════════════════════════════════════════════════════════

@mcp.tool()
def generate_page_model_json(
    page_name: str,
    elements: List[Dict[str, Any]],
    base_url: Optional[str] = None,
    project_path: Optional[str] = None,
    save_to_file: bool = False
) -> Dict[str, Any]:
    """
    Generate a page model JSON file for the Playwright framework.
    
    Args:
        page_name: Name of the page (e.g., "LoginPage", "DashboardPage")
        elements: List of element definitions with name, locator_type, locator_value
        base_url: Optional URL pattern for the page
        project_path: Custom project path
        save_to_file: Whether to save to pagejsons_playwright directory
        
    Returns:
        Generated JSON structure and file path if saved
    """
    # Build page model structure
    page_model = {
        "page_name": page_name,
        "base_url": base_url or "",
        "elements": {}
    }
    
    for elem in elements:
        elem_name = elem.get("name", f"element_{len(page_model['elements'])}")
        
        # Normalize element structure
        element_def = {
            "locator_type": elem.get("locator_type", "css"),
            "locator_value": elem.get("locator_value", elem.get("selector", "")),
        }
        
        # Add optional properties
        if "action" in elem:
            element_def["action"] = elem["action"]
        if "wait" in elem:
            element_def["wait"] = elem["wait"]
        if "description" in elem:
            element_def["description"] = elem["description"]
        
        page_model["elements"][elem_name] = element_def
    
    result = {
        "page_model": page_model,
        "element_count": len(page_model["elements"]),
        "file_path": None,
        "saved": False
    }
    
    if save_to_file:
        proj_path = project_path or DEFAULT_PROJECT_PATH
        json_dir = os.path.join(proj_path, "pagejsons_playwright")
        os.makedirs(json_dir, exist_ok=True)
        
        # Generate filename
        file_name = re.sub(r"([A-Z])", r"_\1", page_name).lower().strip("_")
        file_name = f"{file_name}.json"
        file_path = os.path.join(json_dir, file_name)
        
        with open(file_path, "w", encoding="utf-8") as f:
            json.dump(page_model, f, indent=2)
        
        result["file_path"] = file_path
        result["saved"] = True
    
    return result


@mcp.tool()
def list_page_model_jsons(project_path: Optional[str] = None) -> Dict[str, Any]:
    """
    List all page model JSON files in the project.
    
    Args:
        project_path: Custom project path
        
    Returns:
        List of page model files with metadata
    """
    proj_path = project_path or DEFAULT_PROJECT_PATH
    json_dir = os.path.join(proj_path, "pagejsons_playwright")
    
    result = {
        "directory": json_dir,
        "page_models": [],
        "total_count": 0
    }
    
    if not os.path.exists(json_dir):
        result["error"] = f"Directory not found: {json_dir}"
        return result
    
    for file_name in os.listdir(json_dir):
        if file_name.endswith(".json"):
            file_path = os.path.join(json_dir, file_name)
            
            with open(file_path, "r", encoding="utf-8") as f:
                content = json.load(f)
            
            result["page_models"].append({
                "file_name": file_name,
                "file_path": file_path,
                "page_name": content.get("page_name", file_name),
                "element_count": len(content.get("elements", {})),
                "elements": list(content.get("elements", {}).keys())
            })
    
    result["total_count"] = len(result["page_models"])
    return result


# ═══════════════════════════════════════════════════════════════════════════
# POM GENERATOR (uses existing auto_pom_generator_playwright.py)
# ═══════════════════════════════════════════════════════════════════════════

@mcp.tool()
@auto_correct(
    max_retries=2,
    corrections={
        "file_not_found": lambda **kw: {"action": "create_json_first", "message": "Page JSON not found, create it first"},
        "import_error": lambda **kw: {"action": "check_dependencies", "message": "Missing dependency"}
    }
)
def run_pom_generator(
    page_json_file: Optional[str] = None,
    all_pages: bool = False,
    project_path: Optional[str] = None
) -> Dict[str, Any]:
    """
    Run the POM generator to create Page Object classes from JSON definitions.
    
    Uses the existing auto_pom_generator_playwright.py script.
    
    Args:
        page_json_file: Specific page JSON file to process
        all_pages: Process all page JSON files
        project_path: Custom project path
        
    Returns:
        Generated file paths and status
    """
    proj_path = project_path or DEFAULT_PROJECT_PATH
    
    # Path to the generator script
    generator_script = os.path.join(
        SRC_PATH, "collab", "ui", "utils", "pom_generator", 
        "auto_pom_generator_playwright.py"
    )
    
    if not os.path.exists(generator_script):
        return {"error": f"POM generator script not found: {generator_script}"}
    
    # Build command
    cmd = ["python", generator_script]
    
    if page_json_file:
        json_path = page_json_file
        if not os.path.isabs(json_path):
            json_path = os.path.join(proj_path, "pagejsons_playwright", page_json_file)
        cmd.extend(["--input", json_path])
    elif all_pages:
        json_dir = os.path.join(proj_path, "pagejsons_playwright")
        cmd.extend(["--input-dir", json_dir])
    else:
        return {"error": "Specify page_json_file or set all_pages=True"}
    
    # Output directory
    output_dir = os.path.join(proj_path, "pageobjects")
    cmd.extend(["--output-dir", output_dir])
    
    # Run generator
    try:
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            cwd=SRC_PATH,
            timeout=60
        )
        
        generated_files = []
        
        # List generated files
        if os.path.exists(output_dir):
            for f in os.listdir(output_dir):
                if f.endswith(".py") and f != "__init__.py":
                    generated_files.append(os.path.join(output_dir, f))
        
        return {
            "status": "success" if result.returncode == 0 else "failed",
            "return_code": result.returncode,
            "stdout": result.stdout,
            "stderr": result.stderr,
            "generated_files": generated_files,
            "output_directory": output_dir
        }
        
    except subprocess.TimeoutExpired:
        return {"error": "POM generator timed out after 60 seconds"}
    except Exception as e:
        return {"error": str(e)}


@mcp.tool()
def list_page_objects(project_path: Optional[str] = None) -> Dict[str, Any]:
    """
    List all generated Page Object classes.
    
    Args:
        project_path: Custom project path
        
    Returns:
        List of page object files with class info
    """
    proj_path = project_path or DEFAULT_PROJECT_PATH
    po_dir = os.path.join(proj_path, "pageobjects")
    
    result = {
        "directory": po_dir,
        "page_objects": [],
        "total_count": 0
    }
    
    if not os.path.exists(po_dir):
        result["error"] = f"Directory not found: {po_dir}"
        return result
    
    for file_name in os.listdir(po_dir):
        if file_name.endswith(".py") and file_name != "__init__.py":
            file_path = os.path.join(po_dir, file_name)
            
            with open(file_path, "r", encoding="utf-8") as f:
                content = f.read()
            
            # Extract class name
            class_match = re.search(r"class\s+(\w+)", content)
            
            # Extract methods
            methods = re.findall(r"def\s+(\w+)\s*\(", content)
            
            result["page_objects"].append({
                "file_name": file_name,
                "file_path": file_path,
                "class_name": class_match.group(1) if class_match else None,
                "method_count": len(methods),
                "methods": [m for m in methods if not m.startswith("_")]
            })
    
    result["total_count"] = len(result["page_objects"])
    return result


# ═══════════════════════════════════════════════════════════════════════════
# API OBJECT GENERATOR
# ═══════════════════════════════════════════════════════════════════════════

@mcp.tool()
def generate_api_object(
    api_name: str,
    base_path: str,
    endpoints: List[Dict[str, Any]],
    auth_type: Optional[str] = None,
    project_path: Optional[str] = None,
    save_to_file: bool = False
) -> Dict[str, Any]:
    """
    Generate an API object class for REST API testing.
    
    Args:
        api_name: Name of the API class (e.g., "UserAPI", "ProductAPI")
        base_path: Base path for the API (e.g., "/api/v1/users")
        endpoints: List of endpoint definitions with method, path, params
        auth_type: Authentication type (bearer, basic, api_key, none)
        project_path: Custom project path
        save_to_file: Whether to save to api_objects directory
        
    Returns:
        Generated Python code and file path if saved
    """
    # Generate class template
    class_name = api_name if api_name.endswith("API") else f"{api_name}API"
    
    lines = [
        '"""',
        f'{class_name} - Auto-generated API Object',
        f'Generated: {datetime.now().isoformat()}',
        '"""',
        '',
        'from src.collab.restapi.request.playwright_wrapper import PlaywrightAPIWrapper',
        'from src.collab.restapi.base.base_path_playwright import BasePathPlaywright',
        '',
        '',
        f'class {class_name}(BasePathPlaywright):',
        f'    """API object for {api_name}."""',
        '',
        f'    BASE_PATH = "{base_path}"',
        '',
        '    def __init__(self, api_wrapper: PlaywrightAPIWrapper):',
        '        super().__init__(api_wrapper)',
        '        self.api = api_wrapper',
        ''
    ]
    
    # Generate methods for each endpoint
    for endpoint in endpoints:
        method = endpoint.get("method", "GET").upper()
        path = endpoint.get("path", "")
        name = endpoint.get("name")
        params = endpoint.get("params", [])
        body_schema = endpoint.get("body_schema", {})
        description = endpoint.get("description", f"{method} {path}")
        
        # Generate method name
        if not name:
            # Auto-generate from method and path
            path_parts = path.strip("/").replace("/", "_").replace("{", "").replace("}", "")
            name = f"{method.lower()}_{path_parts}" if path_parts else method.lower()
        
        # Build method signature
        method_params = ["self"]
        
        # Add path parameters
        path_params = re.findall(r"\{(\w+)\}", path)
        for pp in path_params:
            method_params.append(f"{pp}: str")
        
        # Add query parameters
        for param in params:
            param_name = param.get("name", f"param_{len(method_params)}")
            param_type = param.get("type", "str")
            required = param.get("required", False)
            
            if required:
                method_params.append(f"{param_name}: {param_type}")
            else:
                method_params.append(f"{param_name}: {param_type} = None")
        
        # Add body for POST/PUT/PATCH
        if method in ["POST", "PUT", "PATCH"] and body_schema:
            method_params.append("body: dict = None")
        
        lines.append(f'    def {name}({", ".join(method_params)}):')
        lines.append(f'        """')
        lines.append(f'        {description}')
        lines.append(f'        ')
        
        if path_params:
            lines.append(f'        Path Parameters:')
            for pp in path_params:
                lines.append(f'            {pp}: Path parameter')
        
        if params:
            lines.append(f'        Query Parameters:')
            for param in params:
                lines.append(f'            {param.get("name")}: {param.get("description", "Query parameter")}')
        
        lines.append(f'        """')
        
        # Build path
        endpoint_path = f'f"{self.BASE_PATH}{path}"' if path_params else f'self.BASE_PATH + "{path}"'
        lines.append(f'        endpoint = {endpoint_path}')
        
        # Build query params
        if params:
            lines.append('        params = {')
            for param in params:
                pn = param.get("name")
                lines.append(f'            "{pn}": {pn},')
            lines.append('        }')
            lines.append('        params = {k: v for k, v in params.items() if v is not None}')
        
        # Make request
        method_lower = method.lower()
        if method in ["POST", "PUT", "PATCH"]:
            if params:
                lines.append(f'        return self.api.{method_lower}(endpoint, json=body, params=params)')
            else:
                lines.append(f'        return self.api.{method_lower}(endpoint, json=body)')
        else:
            if params:
                lines.append(f'        return self.api.{method_lower}(endpoint, params=params)')
            else:
                lines.append(f'        return self.api.{method_lower}(endpoint)')
        
        lines.append('')
    
    code = "\n".join(lines)
    
    result = {
        "code": code,
        "class_name": class_name,
        "endpoint_count": len(endpoints),
        "file_path": None,
        "saved": False
    }
    
    if save_to_file:
        proj_path = project_path or DEFAULT_PROJECT_PATH
        api_dir = os.path.join(proj_path, "api_objects")
        os.makedirs(api_dir, exist_ok=True)
        
        # Generate filename
        file_name = re.sub(r"([A-Z])", r"_\1", class_name).lower().strip("_") + ".py"
        file_path = os.path.join(api_dir, file_name)
        
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(code)
        
        result["file_path"] = file_path
        result["saved"] = True
    
    return result


# ═══════════════════════════════════════════════════════════════════════════
# STEP DEFINITION GENERATOR
# ═══════════════════════════════════════════════════════════════════════════

@mcp.tool()
def generate_step_definitions(
    feature_file: str,
    project_path: Optional[str] = None,
    save_to_file: bool = False
) -> Dict[str, Any]:
    """
    Generate pytest-bdd step definitions from a feature file.
    
    Args:
        feature_file: Path to the feature file
        project_path: Custom project path
        save_to_file: Whether to save to tests/step_defs directory
        
    Returns:
        Generated Python step definitions
    """
    from mcp_server.tools_requirements import parse_feature_file
    
    proj_path = project_path or DEFAULT_PROJECT_PATH
    
    # Resolve path
    if not os.path.isabs(feature_file):
        feature_file = os.path.join(proj_path, "features", feature_file)
    
    # Parse feature
    parsed = parse_feature_file(feature_file, proj_path)
    
    if "error" in parsed:
        return parsed
    
    # Generate step definitions
    feature_name = parsed.get("feature_name", "Unknown")
    feature_file_name = os.path.basename(feature_file)
    
    lines = [
        '"""',
        f'Step definitions for: {feature_name}',
        f'Feature file: {feature_file_name}',
        f'Generated: {datetime.now().isoformat()}',
        '"""',
        '',
        'import pytest',
        'from pytest_bdd import given, when, then, parsers, scenarios',
        '',
        f'# Link to feature file',
        f'scenarios("../features/{feature_file_name}")',
        '',
        ''
    ]
    
    # Collect all unique steps
    unique_steps = {}
    
    for scenario in parsed.get("scenarios", []):
        for step in scenario.get("steps", []):
            keyword = step["keyword"].lower()
            text = step["text"]
            
            # Normalize step (Given and And are both "given" decorator)
            if keyword == "and" or keyword == "but":
                # Can't determine parent, default to given
                keyword = "given"
            
            # Extract parameters
            params = re.findall(r'"([^"]+)"', text)
            param_placeholders = re.findall(r"<([^>]+)>", text)
            
            # Create step key
            step_key = f"{keyword}:{text}"
            
            if step_key not in unique_steps:
                unique_steps[step_key] = {
                    "keyword": keyword,
                    "text": text,
                    "params": params,
                    "placeholders": param_placeholders
                }
    
    # Generate step functions
    for step_key, step_info in unique_steps.items():
        keyword = step_info["keyword"]
        text = step_info["text"]
        params = step_info["params"]
        placeholders = step_info["placeholders"]
        
        # Create function name
        func_name = re.sub(r"[^a-zA-Z0-9_]", "_", text.lower())
        func_name = re.sub(r"_+", "_", func_name).strip("_")[:50]
        
        # Build decorator
        if params or placeholders:
            # Use parsers for parameterized steps
            pattern = text
            func_params = []
            
            for i, param in enumerate(params):
                var_name = f"param_{i}"
                pattern = pattern.replace(f'"{param}"', f'"{{{var_name}}}"')
                func_params.append(var_name)
            
            for placeholder in placeholders:
                pattern = pattern.replace(f"<{placeholder}>", f"{{{placeholder}}}")
                func_params.append(placeholder)
            
            lines.append(f'@{keyword}(parsers.parse("{pattern}"))')
            lines.append(f'def {func_name}({", ".join(func_params)}):')
        else:
            lines.append(f'@{keyword}("{text}")')
            lines.append(f'def {func_name}():')
        
        lines.append(f'    """Step: {text}"""')
        lines.append(f'    # TODO: Implement step logic')
        lines.append(f'    pass')
        lines.append('')
        lines.append('')
    
    code = "\n".join(lines)
    
    result = {
        "code": code,
        "feature_name": feature_name,
        "step_count": len(unique_steps),
        "file_path": None,
        "saved": False
    }
    
    if save_to_file:
        step_defs_dir = os.path.join(proj_path, "tests", "step_defs")
        os.makedirs(step_defs_dir, exist_ok=True)
        
        # Generate filename from feature
        base_name = os.path.splitext(feature_file_name)[0]
        file_name = f"test_{base_name}.py"
        file_path = os.path.join(step_defs_dir, file_name)
        
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(code)
        
        result["file_path"] = file_path
        result["saved"] = True
    
    return result


@mcp.tool()
def list_step_definitions(project_path: Optional[str] = None) -> Dict[str, Any]:
    """
    List all step definition files in the project.
    
    Args:
        project_path: Custom project path
        
    Returns:
        List of step definition files with step counts
    """
    proj_path = project_path or DEFAULT_PROJECT_PATH
    step_defs_dir = os.path.join(proj_path, "tests", "step_defs")
    
    result = {
        "directory": step_defs_dir,
        "step_files": [],
        "total_count": 0,
        "total_steps": 0
    }
    
    if not os.path.exists(step_defs_dir):
        result["error"] = f"Directory not found: {step_defs_dir}"
        return result
    
    for file_name in os.listdir(step_defs_dir):
        if file_name.endswith(".py") and file_name.startswith("test_"):
            file_path = os.path.join(step_defs_dir, file_name)
            
            with open(file_path, "r", encoding="utf-8") as f:
                content = f.read()
            
            # Count steps
            given_count = len(re.findall(r"@given\s*\(", content))
            when_count = len(re.findall(r"@when\s*\(", content))
            then_count = len(re.findall(r"@then\s*\(", content))
            total_steps = given_count + when_count + then_count
            
            result["step_files"].append({
                "file_name": file_name,
                "file_path": file_path,
                "given_steps": given_count,
                "when_steps": when_count,
                "then_steps": then_count,
                "total_steps": total_steps
            })
            
            result["total_steps"] += total_steps
    
    result["total_count"] = len(result["step_files"])
    return result
