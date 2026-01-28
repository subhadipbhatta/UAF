"""
Page JSON Manager Utility

This utility provides safe operations for managing page JSON files used by the POM generator.
It ensures existing elements are preserved and only validated new elements are added.

Usage:
    from collab.ui.utils.pom_generator.page_json_manager import PageJsonManager
    
    manager = PageJsonManager(project_path="src/projects/my_project")
    
    # Add new elements to an existing page JSON
    manager.add_elements("login_page.json", new_elements)
    
    # Validate elements before adding
    validated = manager.validate_elements(elements)
    
    # Get existing elements from a page JSON
    existing = manager.get_existing_elements("login_page.json")
"""

import json
import os
from typing import List, Dict, Set, Optional, Tuple, Any
from pathlib import Path
from datetime import datetime


class PageJsonManager:
    """
    Manages page JSON files for the POM generator with safe update operations.
    
    Key Features:
    - Preserves existing elements when updating
    - Validates element methods against supported types
    - Provides diff/comparison functionality
    - Creates backups before modifications
    """
    
    # Supported element types and their valid action methods
    ELEMENT_ACTION_METHODS: Dict[str, Set[str]] = {
        "TextBox": {"getValue", "clearText", "setText", "getAttribute"},
        "Button": {"click", "doubleClick", "getAttribute", "getText"},
        "Link": {"click", "getText"},
        "Image": {"doubleClick", "click", "getAttribute"},
        "CheckBox": {"check", "unCheck", "isChecked", "getAttribute"},
        "RadioButton": {"selectRadioButton", "isRadioButtonSelected", "getAttribute"},
        "DropDown": {"selectByIndex", "selectByValue", "selectByText", "getSelectedValue", "getSelectedText"},
        "ComboBox": {"selectByIndex", "selectByValue", "selectByText", "getAllSelectedValues", 
                     "getAllSelectedTexts", "deselectByIndex", "deselectByValue", "deselectByText", "deselectAll"},
        "TextArea": {"getValue", "clearText", "setText"},
        "Label": {"getText"},
        "Div": {"click", "getText", "getAttribute"},
        "Iframe": {"switchToIframeByIndex", "switchToIframeByElement", "switchToParentFrame", "switchToDefaultContent"},
    }
    
    # Supported element types and their valid verification methods
    ELEMENT_VERIFICATION_METHODS: Dict[str, Set[str]] = {
        "TextBox": {"verifyElementValue", "verifyIsElementPresent"},
        "Button": {"verifyElementText", "verifyIsElementPresent"},
        "Link": {"verifyElementText", "verifyIsElementPresent"},
        "Image": {"verifyIsElementPresent", "verifyIsElementDisappeared"},
        "CheckBox": {"verifyIsElementPresent"},
        "RadioButton": {"verifyIsElementPresent"},
        "DropDown": {"verifyIsElementPresent"},
        "ComboBox": {"verifyIsElementPresent"},
        "TextArea": {"verifyElementValue", "verifyIsElementPresent"},
        "Label": {"verifyElementAttribute", "verifyElementText", "verifyIsElementPresent"},
        "Div": {"verifyIsElementPresent"},
        "Iframe": {"verifyIsElementPresent"},
    }
    
    def __init__(self, project_path: str, create_backups: bool = True):
        """
        Initialize the PageJsonManager.
        
        Args:
            project_path: Path to the project directory (e.g., "src/projects/my_project")
            create_backups: Whether to create backups before modifying files
        """
        self.project_path = Path(project_path)
        self.json_dir = self.project_path / "pagejsons_playwright"
        self.create_backups = create_backups
        self.backup_dir = self.json_dir / ".backups"
        
        # Ensure directories exist
        self.json_dir.mkdir(parents=True, exist_ok=True)
        if self.create_backups:
            self.backup_dir.mkdir(parents=True, exist_ok=True)
    
    def get_json_path(self, filename: str) -> Path:
        """Get the full path to a page JSON file."""
        if not filename.endswith(".json"):
            filename = f"{filename}.json"
        return self.json_dir / filename
    
    def file_exists(self, filename: str) -> bool:
        """Check if a page JSON file exists."""
        return self.get_json_path(filename).exists()
    
    def read_json(self, filename: str) -> Optional[List[Dict]]:
        """
        Read a page JSON file.
        
        Args:
            filename: Name of the JSON file (with or without .json extension)
            
        Returns:
            The parsed JSON data, or None if file doesn't exist
        """
        json_path = self.get_json_path(filename)
        if not json_path.exists():
            return None
        
        with open(json_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    
    def write_json(self, filename: str, data: List[Dict], create_backup: bool = None) -> bool:
        """
        Write data to a page JSON file.
        
        Args:
            filename: Name of the JSON file
            data: The JSON data to write
            create_backup: Override the instance-level backup setting
            
        Returns:
            True if successful, False otherwise
        """
        json_path = self.get_json_path(filename)
        should_backup = create_backup if create_backup is not None else self.create_backups
        
        # Create backup if file exists and backups are enabled
        if should_backup and json_path.exists():
            self._create_backup(json_path)
        
        with open(json_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2)
        
        return True
    
    def _create_backup(self, json_path: Path) -> Path:
        """Create a timestamped backup of a JSON file."""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        backup_name = f"{json_path.stem}_{timestamp}.json"
        backup_path = self.backup_dir / backup_name
        
        with open(json_path, 'r', encoding='utf-8') as src:
            with open(backup_path, 'w', encoding='utf-8') as dst:
                dst.write(src.read())
        
        return backup_path
    
    def get_existing_elements(self, filename: str) -> Dict[str, Dict]:
        """
        Get all existing elements from a page JSON file.
        
        Args:
            filename: Name of the JSON file
            
        Returns:
            Dictionary mapping elementName to element definition
        """
        data = self.read_json(filename)
        if not data or not data[0].get("locators"):
            return {}
        
        return {loc["elementName"]: loc for loc in data[0]["locators"]}
    
    def get_existing_element_names(self, filename: str) -> Set[str]:
        """
        Get all existing element names from a page JSON file.
        
        Args:
            filename: Name of the JSON file
            
        Returns:
            Set of element names
        """
        return set(self.get_existing_elements(filename).keys())
    
    def validate_element(self, element: Dict) -> Tuple[bool, List[str]]:
        """
        Validate an element definition against supported methods.
        
        Args:
            element: Element definition dictionary
            
        Returns:
            Tuple of (is_valid, list_of_errors)
        """
        errors = []
        element_type = element.get("elementType", "")
        element_name = element.get("elementName", "unknown")
        
        # Check element type is supported
        if element_type not in self.ELEMENT_ACTION_METHODS:
            errors.append(f"Unsupported element type: {element_type}")
            return False, errors
        
        # Validate action methods
        action_methods = element.get("elementActionMethods", "")
        if action_methods:
            methods = {m.strip() for m in action_methods.split(",")}
            supported = self.ELEMENT_ACTION_METHODS[element_type]
            invalid = methods - supported
            if invalid:
                errors.append(f"Invalid action methods for {element_type} '{element_name}': {invalid}")
        
        # Validate verification methods
        verification_methods = element.get("elementVerificationMethods", "")
        if verification_methods:
            methods = {m.strip() for m in verification_methods.split(",")}
            supported = self.ELEMENT_VERIFICATION_METHODS[element_type]
            invalid = methods - supported
            if invalid:
                errors.append(f"Invalid verification methods for {element_type} '{element_name}': {invalid}")
        
        # Validate locatorChain (optional)
        locator_chain = element.get("locatorChain")
        if locator_chain is not None:
            valid_chains = ["first", "last", "nth"]
            if locator_chain not in valid_chains:
                errors.append(f"Invalid locatorChain '{locator_chain}' for '{element_name}'. Must be one of: {valid_chains}")
        
        # Validate waitAction (optional)
        wait_action = element.get("waitAction")
        if wait_action is not None:
            if not isinstance(wait_action, dict):
                errors.append(f"waitAction for '{element_name}' must be a dictionary")
            else:
                wait_type = wait_action.get("type")
                valid_wait_types = ["wait_for_visible", "wait_for_hidden", "wait_for_attached", "wait_for_detached", "none"]
                if wait_type not in valid_wait_types:
                    errors.append(f"Invalid waitAction.type '{wait_type}' for '{element_name}'. Must be one of: {valid_wait_types}")
                
                timeout = wait_action.get("timeout")
                if timeout is not None:
                    if not isinstance(timeout, int) or timeout <= 0:
                        errors.append(f"waitAction.timeout for '{element_name}' must be a positive integer")
                
                state = wait_action.get("state")
                if state is not None:
                    valid_states = ["visible", "hidden", "attached", "detached"]
                    if state not in valid_states:
                        errors.append(f"Invalid waitAction.state '{state}' for '{element_name}'. Must be one of: {valid_states}")
        
        # Validate isDynamic and dynamicParameter (optional)
        is_dynamic = element.get("isDynamic", False)
        if is_dynamic:
            dynamic_param = element.get("dynamicParameter")
            if not dynamic_param:
                errors.append(f"dynamicParameter is required when isDynamic=true for '{element_name}'")
            elif not isinstance(dynamic_param, str):
                errors.append(f"dynamicParameter for '{element_name}' must be a string")
        
        return len(errors) == 0, errors
    
    def validate_elements(self, elements: List[Dict]) -> Tuple[List[Dict], List[Dict], List[str]]:
        """
        Validate a list of elements.
        
        Args:
            elements: List of element definitions
            
        Returns:
            Tuple of (valid_elements, invalid_elements, all_errors)
        """
        valid = []
        invalid = []
        all_errors = []
        
        for element in elements:
            is_valid, errors = self.validate_element(element)
            if is_valid:
                valid.append(element)
            else:
                invalid.append(element)
                all_errors.extend(errors)
        
        return valid, invalid, all_errors
    
    def compare_elements(self, filename: str, new_elements: List[Dict]) -> Dict[str, List[Dict]]:
        """
        Compare new elements with existing ones in a file.
        
        Args:
            filename: Name of the JSON file
            new_elements: List of new element definitions
            
        Returns:
            Dictionary with keys: 'existing', 'new', 'to_add'
        """
        existing_names = self.get_existing_element_names(filename)
        
        result = {
            'existing': [],  # Elements that already exist (will be preserved)
            'new': [],       # Elements not in file (candidates for adding)
            'to_add': [],    # Validated new elements ready to add
        }
        
        for element in new_elements:
            element_name = element.get("elementName", "")
            if element_name in existing_names:
                result['existing'].append(element)
            else:
                result['new'].append(element)
        
        # Validate the new elements
        valid, invalid, errors = self.validate_elements(result['new'])
        result['to_add'] = valid
        
        if errors:
            print(f"Validation errors for {filename}:")
            for error in errors:
                print(f"  - {error}")
        
        return result
    
    def add_elements(self, filename: str, new_elements: List[Dict], 
                     validate: bool = True, force: bool = False) -> Dict[str, Any]:
        """
        Add new elements to a page JSON file, preserving existing ones.
        
        Args:
            filename: Name of the JSON file
            new_elements: List of new element definitions to add
            validate: Whether to validate elements before adding
            force: If True, add elements even if file doesn't exist (creates new file)
            
        Returns:
            Dictionary with operation results
        """
        result = {
            'success': False,
            'existing_count': 0,
            'added_count': 0,
            'skipped_existing': [],
            'skipped_invalid': [],
            'added': [],
            'errors': [],
        }
        
        # Check if file exists
        if not self.file_exists(filename):
            if not force:
                result['errors'].append(f"File does not exist: {filename}. Use force=True to create.")
                return result
            else:
                # Create new file structure
                data = self._create_new_page_json(filename)
        else:
            data = self.read_json(filename)
        
        existing_names = {loc["elementName"] for loc in data[0].get("locators", [])}
        result['existing_count'] = len(existing_names)
        
        # Process new elements
        for element in new_elements:
            element_name = element.get("elementName", "")
            
            # Skip if already exists
            if element_name in existing_names:
                result['skipped_existing'].append(element_name)
                continue
            
            # Validate if requested
            if validate:
                is_valid, errors = self.validate_element(element)
                if not is_valid:
                    result['skipped_invalid'].append((element_name, errors))
                    result['errors'].extend(errors)
                    continue
            
            # Add the element
            data[0]["locators"].append(element)
            result['added'].append(element_name)
        
        # Write the updated file
        if result['added']:
            self.write_json(filename, data)
        
        result['success'] = True
        result['added_count'] = len(result['added'])
        
        return result
    
    def _create_new_page_json(self, filename: str) -> List[Dict]:
        """Create a new page JSON structure from filename."""
        # Convert filename to page name (e.g., "login_page.json" -> "LoginPage")
        page_name = filename.replace(".json", "").replace("_page", "Page")
        page_name = "".join(word.capitalize() for word in page_name.split("_"))
        
        return [{
            "pageName": page_name,
            "operation": "create",
            "parentClassName": "NA",
            "childClassNames": "NA",
            "locators": []
        }]
    
    def remove_element(self, filename: str, element_name: str) -> bool:
        """
        Remove an element from a page JSON file.
        
        Args:
            filename: Name of the JSON file
            element_name: Name of the element to remove
            
        Returns:
            True if element was removed, False otherwise
        """
        data = self.read_json(filename)
        if not data:
            return False
        
        original_count = len(data[0]["locators"])
        data[0]["locators"] = [
            loc for loc in data[0]["locators"] 
            if loc["elementName"] != element_name
        ]
        
        if len(data[0]["locators"]) < original_count:
            self.write_json(filename, data)
            return True
        
        return False
    
    def list_files(self) -> List[str]:
        """List all page JSON files in the project."""
        if not self.json_dir.exists():
            return []
        return [f.name for f in self.json_dir.glob("*.json") if f.is_file()]
    
    def get_summary(self, filename: str) -> Dict[str, Any]:
        """
        Get a summary of a page JSON file.
        
        Args:
            filename: Name of the JSON file
            
        Returns:
            Dictionary with file summary
        """
        data = self.read_json(filename)
        if not data:
            return {"exists": False}
        
        locators = data[0].get("locators", [])
        element_types = {}
        for loc in locators:
            etype = loc.get("elementType", "Unknown")
            element_types[etype] = element_types.get(etype, 0) + 1
        
        return {
            "exists": True,
            "pageName": data[0].get("pageName", "Unknown"),
            "totalElements": len(locators),
            "elementTypes": element_types,
            "elementNames": [loc["elementName"] for loc in locators],
        }
    
    def print_summary(self, filename: str = None):
        """Print a summary of one or all page JSON files."""
        if filename:
            files = [filename]
        else:
            files = self.list_files()
        
        for f in files:
            summary = self.get_summary(f)
            print(f"\n{'='*60}")
            print(f"File: {f}")
            print(f"{'='*60}")
            
            if not summary["exists"]:
                print("  File does not exist")
                continue
            
            print(f"  Page Name: {summary['pageName']}")
            print(f"  Total Elements: {summary['totalElements']}")
            print(f"  Element Types: {summary['elementTypes']}")
            print(f"  Elements: {', '.join(summary['elementNames'])}")


def create_element(
    name: str,
    element_type: str,
    locator_type: str,
    locator_value: str,
    action_methods: List[str] = None,
    verification_methods: List[str] = None,
    locator_chain: Optional[str] = None,
    wait_action: Optional[Dict] = None,
    is_dynamic: bool = False,
    dynamic_parameter: Optional[str] = None
) -> Dict:
    """
    Helper function to create an element definition.
    
    Args:
        name: Element name (snake_case)
        element_type: Type of element (Button, TextBox, etc.)
        locator_type: Type of locator (css_selector, id, xpath, etc.)
        locator_value: The locator value
        action_methods: List of action methods (optional, will use defaults)
        verification_methods: List of verification methods (optional, will use defaults)
        locator_chain: Optional chain type ("first", "last", "nth")
        wait_action: Optional wait action dict with "type", "timeout", "state"
        is_dynamic: Whether locator has dynamic parameters
        dynamic_parameter: Parameter name(s) if dynamic (comma-separated for multiple)
        
    Returns:
        Element definition dictionary
    """
    # Use defaults if not specified
    if action_methods is None:
        action_methods = list(PageJsonManager.ELEMENT_ACTION_METHODS.get(element_type, []))
    if verification_methods is None:
        verification_methods = list(PageJsonManager.ELEMENT_VERIFICATION_METHODS.get(element_type, []))
    
    element = {
        "elementName": name,
        "elementType": element_type,
        "locatorIdentifierType": locator_type,
        "locatorIdentifierValue": locator_value,
        "elementActionMethods": ",".join(action_methods),
        "elementVerificationMethods": ",".join(verification_methods)
    }
    
    # Add optional fields if provided
    if locator_chain is not None:
        element["locatorChain"] = locator_chain
    
    if wait_action is not None:
        element["waitAction"] = wait_action
    
    if is_dynamic:
        element["isDynamic"] = True
        if dynamic_parameter:
            element["dynamicParameter"] = dynamic_parameter
    
    return element


# CLI usage
if __name__ == "__main__":
    import sys
    
    if len(sys.argv) < 2:
        print("Usage: python page_json_manager.py <project_path> [command] [args...]")
        print("\nCommands:")
        print("  list                    - List all page JSON files")
        print("  summary [filename]      - Show summary of one or all files")
        print("  elements <filename>     - List elements in a file")
        print("  validate <filename>     - Validate elements in a file")
        sys.exit(1)
    
    project_path = sys.argv[1]
    command = sys.argv[2] if len(sys.argv) > 2 else "list"
    
    manager = PageJsonManager(project_path)
    
    if command == "list":
        files = manager.list_files()
        print(f"\nPage JSON files in {project_path}:")
        for f in files:
            print(f"  - {f}")
    
    elif command == "summary":
        filename = sys.argv[3] if len(sys.argv) > 3 else None
        manager.print_summary(filename)
    
    elif command == "elements":
        if len(sys.argv) < 4:
            print("Usage: python page_json_manager.py <project_path> elements <filename>")
            sys.exit(1)
        filename = sys.argv[3]
        elements = manager.get_existing_elements(filename)
        print(f"\nElements in {filename}:")
        for name, elem in elements.items():
            print(f"  - {name} ({elem['elementType']}): {elem['locatorIdentifierType']}={elem['locatorIdentifierValue']}")
    
    elif command == "validate":
        if len(sys.argv) < 4:
            print("Usage: python page_json_manager.py <project_path> validate <filename>")
            sys.exit(1)
        filename = sys.argv[3]
        elements = manager.get_existing_elements(filename)
        print(f"\nValidating {filename}:")
        all_valid = True
        for name, elem in elements.items():
            is_valid, errors = manager.validate_element(elem)
            status = "✓" if is_valid else "✗"
            print(f"  {status} {name}")
            if errors:
                all_valid = False
                for err in errors:
                    print(f"      - {err}")
        
        if all_valid:
            print("\n✓ All elements are valid!")
        else:
            print("\n✗ Some elements have validation errors")
    
    else:
        print(f"Unknown command: {command}")
        sys.exit(1)
