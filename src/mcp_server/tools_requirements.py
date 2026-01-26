"""
Requirements & BDD Tools
========================

Tools for:
- User Story Parser: Extract Gherkin-ready requirements from user stories
- Scenario Builder: Build BDD scenarios with steps and examples
- Feature Template Engine: Generate .feature files
"""

import os
import re
from typing import Optional, List, Dict, Any

from mcp_server import mcp, DEFAULT_PROJECT_PATH
from mcp_server.utils import auto_correct, ensure_list


# ═══════════════════════════════════════════════════════════════════════════
# USER STORY PARSER
# ═══════════════════════════════════════════════════════════════════════════

@mcp.tool()
def parse_user_story(user_story: str) -> Dict[str, Any]:
    """
    Extract Gherkin-ready requirements from raw user story text.
    
    Parses user stories in format:
    "As a [role], I want [feature], so that [benefit]"
    
    Also extracts acceptance criteria if present.
    
    Args:
        user_story: Raw user story text
        
    Returns:
        Dictionary with parsed components and suggested Gherkin scenarios
    """
    result = {
        "role": None,
        "feature": None,
        "benefit": None,
        "acceptance_criteria": [],
        "suggested_scenarios": [],
        "parsed_successfully": False
    }
    
    # Parse "As a... I want... So that..." pattern
    as_a_pattern = r"[Aa]s\s+(?:a|an)\s+(.+?),?\s+[Ii]\s+want\s+(?:to\s+)?(.+?),?\s+[Ss]o\s+that\s+(.+?)(?:\.|$)"
    match = re.search(as_a_pattern, user_story, re.DOTALL)
    
    if match:
        result["role"] = match.group(1).strip()
        result["feature"] = match.group(2).strip()
        result["benefit"] = match.group(3).strip()
        result["parsed_successfully"] = True
    else:
        # Try simpler pattern without "so that"
        simple_pattern = r"[Aa]s\s+(?:a|an)\s+(.+?),?\s+[Ii]\s+want\s+(?:to\s+)?(.+?)(?:\.|$)"
        simple_match = re.search(simple_pattern, user_story, re.DOTALL)
        if simple_match:
            result["role"] = simple_match.group(1).strip()
            result["feature"] = simple_match.group(2).strip()
            result["parsed_successfully"] = True
    
    # Extract acceptance criteria (lines starting with - or * or numbered)
    ac_patterns = [
        r"[Aa]cceptance\s+[Cc]riteria:?\s*([\s\S]*?)(?:\n\n|$)",
        r"[Cc]riteria:?\s*([\s\S]*?)(?:\n\n|$)",
        r"[Rr]equirements?:?\s*([\s\S]*?)(?:\n\n|$)"
    ]
    
    for pattern in ac_patterns:
        ac_match = re.search(pattern, user_story)
        if ac_match:
            criteria_text = ac_match.group(1)
            # Match bullet points, numbers, or checkboxes
            criteria = re.findall(r"[-*•]\s*(.+)|^\d+[.)]\s*(.+)|\[[ x]\]\s*(.+)", criteria_text, re.MULTILINE)
            for match_groups in criteria:
                criterion = next((g for g in match_groups if g), None)
                if criterion:
                    result["acceptance_criteria"].append(criterion.strip())
            break
    
    # Generate suggested scenarios
    if result["feature"]:
        # Happy path scenario
        result["suggested_scenarios"].append({
            "name": f"Successful {result['feature']}",
            "type": "happy_path",
            "given": [f"the {result['role'] or 'user'} is on the application"],
            "when": [f"the {result['role'] or 'user'} {result['feature']}"],
            "then": ["the expected result is displayed"]
        })
        
        # Error scenario
        result["suggested_scenarios"].append({
            "name": f"Failed {result['feature']} with invalid input",
            "type": "negative",
            "given": [f"the {result['role'] or 'user'} is on the application"],
            "when": [f"the {result['role'] or 'user'} attempts to {result['feature']} with invalid data"],
            "then": ["an appropriate error message is displayed"]
        })
        
        # Generate scenarios from acceptance criteria
        for i, ac in enumerate(result["acceptance_criteria"], 1):
            scenario_name = ac[:60] if len(ac) > 60 else ac
            result["suggested_scenarios"].append({
                "name": scenario_name,
                "type": "acceptance_criteria",
                "given": ["the precondition is met"],
                "when": ["the action is performed"],
                "then": [ac]
            })
    
    return result


# ═══════════════════════════════════════════════════════════════════════════
# SCENARIO BUILDER
# ═══════════════════════════════════════════════════════════════════════════

@mcp.tool()
def build_scenario(
    scenario_name: str,
    given_steps: List[str],
    when_steps: List[str],
    then_steps: List[str],
    tags: Optional[List[str]] = None,
    examples: Optional[List[Dict[str, str]]] = None,
    background_steps: Optional[List[str]] = None
) -> Dict[str, Any]:
    """
    Build a BDD scenario from component steps.
    
    Args:
        scenario_name: Name of the scenario
        given_steps: List of Given step texts
        when_steps: List of When step texts  
        then_steps: List of Then step texts
        tags: Optional list of tags (e.g., ["smoke", "login"])
        examples: Optional list of example data for Scenario Outline
        background_steps: Optional background steps (shared across scenarios)
        
    Returns:
        Dictionary with formatted Gherkin scenario and metadata
    """
    given_steps = ensure_list(given_steps)
    when_steps = ensure_list(when_steps)
    then_steps = ensure_list(then_steps)
    tags = ensure_list(tags) if tags else []
    
    lines = []
    
    # Add tags
    if tags:
        tag_line = " ".join(f"@{tag}" for tag in tags)
        lines.append(f"  {tag_line}")
    
    # Determine if this is a Scenario Outline (has examples or placeholders)
    has_placeholders = any("<" in step and ">" in step 
                          for step in given_steps + when_steps + then_steps)
    is_outline = (examples and len(examples) > 0) or has_placeholders
    scenario_keyword = "Scenario Outline" if is_outline else "Scenario"
    
    lines.append(f"  {scenario_keyword}: {scenario_name}")
    
    # Add Given steps
    for i, step in enumerate(given_steps):
        keyword = "Given" if i == 0 else "And"
        lines.append(f"    {keyword} {step}")
    
    # Add When steps
    for i, step in enumerate(when_steps):
        keyword = "When" if i == 0 else "And"
        lines.append(f"    {keyword} {step}")
    
    # Add Then steps
    for i, step in enumerate(then_steps):
        keyword = "Then" if i == 0 else "And"
        lines.append(f"    {keyword} {step}")
    
    # Add Examples table if Scenario Outline
    if is_outline and examples:
        lines.append("")
        lines.append("    Examples:")
        
        # Get headers from first example
        headers = list(examples[0].keys())
        header_line = "      | " + " | ".join(headers) + " |"
        lines.append(header_line)
        
        # Add data rows
        for example in examples:
            values = [str(example.get(h, "")) for h in headers]
            data_line = "      | " + " | ".join(values) + " |"
            lines.append(data_line)
    
    gherkin_text = "\n".join(lines)
    
    # Extract parameters from steps
    all_steps = given_steps + when_steps + then_steps
    parameters = set()
    for step in all_steps:
        params = re.findall(r"<([^>]+)>", step)
        parameters.update(params)
    
    return {
        "gherkin": gherkin_text,
        "scenario_name": scenario_name,
        "scenario_type": scenario_keyword,
        "step_count": len(given_steps) + len(when_steps) + len(then_steps),
        "parameters": list(parameters),
        "tags": tags,
        "has_examples": bool(examples)
    }


# ═══════════════════════════════════════════════════════════════════════════
# FEATURE TEMPLATE ENGINE
# ═══════════════════════════════════════════════════════════════════════════

@mcp.tool()
def generate_feature_file(
    feature_name: str,
    feature_description: str,
    scenarios: List[Dict[str, Any]],
    tags: Optional[List[str]] = None,
    background: Optional[List[str]] = None,
    save_to_file: bool = False,
    project_path: Optional[str] = None
) -> Dict[str, Any]:
    """
    Generate a complete .feature file using framework headers.
    
    Args:
        feature_name: Name of the feature
        feature_description: Description of the feature
        scenarios: List of scenario dicts (from build_scenario) or raw gherkin strings
        tags: Optional feature-level tags
        background: Optional list of background steps
        save_to_file: Whether to save to features/ directory
        project_path: Optional custom project path
        
    Returns:
        Dictionary with feature content, file path if saved, and metadata
    """
    lines = []
    
    # Feature-level tags
    if tags:
        tag_line = " ".join(f"@{tag}" for tag in ensure_list(tags))
        lines.append(tag_line)
    
    # Feature header
    lines.append(f"Feature: {feature_name}")
    
    # Description (indented)
    for desc_line in feature_description.split("\n"):
        if desc_line.strip():
            lines.append(f"  {desc_line.strip()}")
    
    lines.append("")
    
    # Background if provided
    if background:
        lines.append("  Background:")
        for i, step in enumerate(ensure_list(background)):
            keyword = "Given" if i == 0 else "And"
            lines.append(f"    {keyword} {step}")
        lines.append("")
    
    # Add scenarios
    total_steps = 0
    for scenario in scenarios:
        if isinstance(scenario, dict):
            if "gherkin" in scenario:
                lines.append(scenario["gherkin"])
                total_steps += scenario.get("step_count", 0)
            else:
                # Build from dict structure
                built = build_scenario(
                    scenario.get("name", "Unnamed Scenario"),
                    scenario.get("given", []),
                    scenario.get("when", []),
                    scenario.get("then", []),
                    scenario.get("tags"),
                    scenario.get("examples")
                )
                lines.append(built["gherkin"])
                total_steps += built["step_count"]
        else:
            # Raw gherkin string
            lines.append(str(scenario))
        lines.append("")
    
    feature_content = "\n".join(lines)
    
    result = {
        "content": feature_content,
        "feature_name": feature_name,
        "scenario_count": len(scenarios),
        "total_steps": total_steps,
        "file_path": None,
        "saved": False
    }
    
    if save_to_file:
        proj_path = project_path or DEFAULT_PROJECT_PATH
        features_dir = os.path.join(proj_path, "features")
        os.makedirs(features_dir, exist_ok=True)
        
        # Generate filename (sanitize)
        file_name = re.sub(r"[^a-zA-Z0-9_]", "_", feature_name.lower())
        file_name = re.sub(r"_+", "_", file_name).strip("_") + ".feature"
        file_path = os.path.join(features_dir, file_name)
        
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(feature_content)
        
        result["file_path"] = file_path
        result["saved"] = True
    
    return result


# ═══════════════════════════════════════════════════════════════════════════
# FEATURE FILE UTILITIES
# ═══════════════════════════════════════════════════════════════════════════

@mcp.tool()
def list_existing_features(project_path: Optional[str] = None) -> Dict[str, Any]:
    """
    List all existing feature files in the project.
    
    Args:
        project_path: Optional custom project path
        
    Returns:
        Dictionary with feature files and their metadata
    """
    proj_path = project_path or DEFAULT_PROJECT_PATH
    features_dir = os.path.join(proj_path, "features")
    
    result = {
        "features_directory": features_dir,
        "features": [],
        "total_count": 0
    }
    
    if not os.path.exists(features_dir):
        result["error"] = f"Features directory not found: {features_dir}"
        return result
    
    for file_name in os.listdir(features_dir):
        if file_name.endswith(".feature"):
            file_path = os.path.join(features_dir, file_name)
            
            with open(file_path, "r", encoding="utf-8") as f:
                content = f.read()
            
            # Extract feature name
            feature_match = re.search(r"Feature:\s*(.+)", content)
            
            # Extract scenarios
            scenario_matches = re.findall(r"Scenario(?:\s+Outline)?:\s*(.+)", content)
            
            # Extract tags
            tag_matches = re.findall(r"@(\w+)", content)
            
            result["features"].append({
                "file_name": file_name,
                "file_path": file_path,
                "feature_name": feature_match.group(1).strip() if feature_match else None,
                "scenario_count": len(scenario_matches),
                "scenarios": scenario_matches,
                "tags": list(set(tag_matches))
            })
    
    result["total_count"] = len(result["features"])
    return result


@mcp.tool()
def parse_feature_file(
    feature_file: str,
    project_path: Optional[str] = None
) -> Dict[str, Any]:
    """
    Parse an existing feature file and extract its components.
    
    Args:
        feature_file: Feature file name or path
        project_path: Optional custom project path
        
    Returns:
        Parsed feature structure
    """
    proj_path = project_path or DEFAULT_PROJECT_PATH
    
    # Resolve path
    if os.path.isabs(feature_file):
        file_path = feature_file
    else:
        file_path = os.path.join(proj_path, "features", feature_file)
    
    if not os.path.exists(file_path):
        return {"error": f"Feature file not found: {file_path}"}
    
    with open(file_path, "r", encoding="utf-8") as f:
        content = f.read()
    
    result = {
        "file_path": file_path,
        "feature_name": None,
        "description": [],
        "tags": [],
        "background": [],
        "scenarios": []
    }
    
    # Extract feature-level tags
    feature_tag_match = re.match(r"^\s*(@[\w\s@]+)\s*\n\s*Feature:", content)
    if feature_tag_match:
        result["tags"] = re.findall(r"@(\w+)", feature_tag_match.group(1))
    
    # Extract feature name
    feature_match = re.search(r"Feature:\s*(.+)", content)
    if feature_match:
        result["feature_name"] = feature_match.group(1).strip()
    
    # Extract background
    background_match = re.search(r"Background:\s*\n((?:\s+(?:Given|And|When|Then).+\n?)+)", content)
    if background_match:
        steps = re.findall(r"(?:Given|And|When|Then)\s+(.+)", background_match.group(1))
        result["background"] = steps
    
    # Extract scenarios
    scenario_pattern = r"(@[\w\s@]*\n)?\s*Scenario(?:\s+Outline)?:\s*(.+)\n((?:\s+(?:Given|When|Then|And|But).+\n?)+)"
    for match in re.finditer(scenario_pattern, content):
        tags_str = match.group(1) or ""
        scenario_tags = re.findall(r"@(\w+)", tags_str)
        scenario_name = match.group(2).strip()
        steps_block = match.group(3)
        
        steps = []
        for step_match in re.finditer(r"(Given|When|Then|And|But)\s+(.+)", steps_block):
            steps.append({
                "keyword": step_match.group(1),
                "text": step_match.group(2).strip()
            })
        
        result["scenarios"].append({
            "name": scenario_name,
            "tags": scenario_tags,
            "steps": steps
        })
    
    return result
