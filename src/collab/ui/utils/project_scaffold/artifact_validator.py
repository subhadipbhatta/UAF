"""
Artifact Validator

Validates generated project artifacts including:
- Directory structure
- Required files
- File content (no unsubstituted variables)
- Python syntax
- INI/JSON syntax
- Feature file format
- Page JSON schema
- Method references (action/verification methods against framework)
- Step definition method calls against Page Objects
- NO hardcoded locators in step definitions (ENFORCED)
"""
import os
import re
import ast
import json
import logging
import configparser
from pathlib import Path
from typing import Dict, List, Optional, Tuple, Set
from dataclasses import dataclass, field
from enum import Enum

logger = logging.getLogger(__name__)


# Valid action methods from framework constants
VALID_ACTION_METHODS = {
    'TextBox': {'getValue', 'clearText', 'setText', 'getAttribute'},
    'DropDown': {'selectByIndex', 'selectByValue', 'selectByText', 'getSelectedValue', 'getSelectedText'},
    'Link': {'click', 'getText'},
    'Button': {'click', 'doubleClick', 'getAttribute', 'getText'},
    'Image': {'doubleClick', 'click', 'getAttribute'},
    'CheckBox': {'check', 'unCheck', 'isChecked', 'getAttribute'},
    'RadioButton': {'selectRadioButton', 'isRadioButtonSelected', 'getAttribute'},
    'ComboBox': {'click', 'selectOption', 'getSelectedOption', 'clearSelection', 'typeAndSelect', 
                 'selectByIndex', 'selectByValue', 'selectByText', 'getAllSelectedValues', 
                 'getAllSelectedTexts', 'deselectByIndex', 'deselectByValue', 'deselectByText', 'deselectAll'},
    'TextArea': {'getValue', 'clearText', 'setText'},
    'Label': {'getText'},
    'Div': {'click', 'getText', 'getAttribute'},
    'Iframe': {'switchToIframeByIndex', 'switchToIframeByElement', 'switchToParentFrame', 'switchToDefaultContent'},
    'ListBox': {'click', 'selectOption', 'getSelectedOptions', 'clearSelection', 'getOptionsCount'},
    'Option': {'click', 'getText', 'isSelected'},
    'MenuItem': {'click', 'getText', 'hover'},
    'Menu': {'click', 'getText', 'hover'},
    'Tab': {'click', 'getText', 'isSelected'},
    'TabPanel': {'getText', 'isVisible'},
    'Dialog': {'getText', 'close', 'isOpen'},
    'Grid': {'click', 'getText', 'getRowCount', 'getCellValue', 'getColumnCount'},
    'GridCell': {'click', 'getText', 'doubleClick'},
    'Tree': {'click', 'expand', 'collapse', 'isExpanded'},
    'TreeItem': {'click', 'getText', 'expand', 'collapse', 'select', 'isExpanded'},
    'Slider': {'setValue', 'getValue', 'getAttribute'},
    'Spinner': {'isVisible', 'waitForHidden'},
    'Alert': {'getText', 'accept', 'dismiss'},
    'Tooltip': {'getText', 'isVisible'},
}

# Valid verification methods from framework constants
VALID_VERIFICATION_METHODS = {
    'TextBox': {'verifyElementValue', 'verifyIsElementPresent'},
    'DropDown': {'verifyIsElementPresent', 'verifySelectedOption'},
    'Link': {'verifyElementText', 'verifyIsElementPresent'},
    'Button': {'verifyElementText', 'verifyIsElementPresent'},
    'Image': {'verifyIsElementPresent', 'verifyIsElementDisappeared'},
    'CheckBox': {'verifyIsElementPresent', 'verifyIsChecked'},
    'RadioButton': {'verifyIsElementPresent', 'verifyIsChecked'},
    'ComboBox': {'verifyIsElementPresent', 'verifySelectedOption', 'verifyOptionsCount'},
    'TextArea': {'verifyElementValue', 'verifyIsElementPresent'},
    'Label': {'verifyElementAttribute', 'verifyElementText', 'verifyIsElementPresent'},
    'Div': {'verifyIsElementPresent'},
    'Iframe': {'verifyIsElementPresent'},
    'ListBox': {'verifyIsElementPresent', 'verifySelectedOption', 'verifyOptionsCount'},
    'Option': {'verifyIsElementPresent', 'verifyIsSelected'},
    'MenuItem': {'verifyIsElementPresent', 'verifyElementText'},
    'Menu': {'verifyIsElementPresent', 'verifyElementText'},
    'Tab': {'verifyIsElementPresent', 'verifyIsSelected', 'verifyElementText'},
    'TabPanel': {'verifyIsElementPresent', 'verifyIsVisible'},
    'Dialog': {'verifyIsElementPresent', 'verifyIsOpen'},
    'Grid': {'verifyIsElementPresent', 'verifyRowCount'},
    'GridCell': {'verifyIsElementPresent', 'verifyElementText'},
    'Tree': {'verifyIsElementPresent', 'verifyIsExpanded'},
    'TreeItem': {'verifyIsElementPresent', 'verifyIsExpanded', 'verifyIsSelected'},
    'Slider': {'verifyIsElementPresent', 'verifyElementValue'},
    'Spinner': {'verifyIsElementPresent', 'verifyIsVisible', 'verifyIsHidden'},
    'Alert': {'verifyIsElementPresent', 'verifyElementText'},
    'Tooltip': {'verifyIsElementPresent', 'verifyElementText', 'verifyIsVisible'},
}

# All valid element types
VALID_ELEMENT_TYPES = set(VALID_ACTION_METHODS.keys())

# Patterns that indicate hardcoded locators in step definitions (FORBIDDEN)
HARDCODED_LOCATOR_PATTERNS = [
    # CSS selectors
    (r'\.locator\s*\(\s*["\']', 'page.locator() with CSS selector'),
    (r'\.query_selector\s*\(\s*["\']', 'query_selector() with CSS selector'),
    (r'\.get_by_role\s*\(\s*["\']', 'get_by_role() direct call'),
    (r'\.get_by_text\s*\(\s*["\']', 'get_by_text() direct call'),
    (r'\.get_by_label\s*\(\s*["\']', 'get_by_label() direct call'),
    (r'\.get_by_placeholder\s*\(\s*["\']', 'get_by_placeholder() direct call'),
    (r'\.get_by_test_id\s*\(\s*["\']', 'get_by_test_id() direct call'),
    (r'\.get_by_alt_text\s*\(\s*["\']', 'get_by_alt_text() direct call'),
    (r'\.get_by_title\s*\(\s*["\']', 'get_by_title() direct call'),
    
    # XPath patterns
    (r'xpath\s*=\s*["\']', 'xpath= selector'),
    (r'["\']//[a-zA-Z]', 'XPath expression (//...)'),
    
    # CSS selector patterns in strings
    (r'["\']#[a-zA-Z][a-zA-Z0-9_-]*["\']', 'CSS ID selector (#id)'),
    (r'["\']\\.[a-zA-Z][a-zA-Z0-9_-]*["\']', 'CSS class selector (.class)'),
    (r'["\']\[data-', 'CSS attribute selector ([data-...])'),
    (r'["\']\[role=', 'CSS role attribute selector'),
    (r'["\']\[name=', 'CSS name attribute selector'),
    (r'["\']\[aria-', 'CSS aria attribute selector'),
    
    # Role-based locator patterns
    (r'role\s*=\s*["\']button', 'role=button locator'),
    (r'role\s*=\s*["\']textbox', 'role=textbox locator'),
    (r'role\s*=\s*["\']link', 'role=link locator'),
    (r'role\s*=\s*["\']combobox', 'role=combobox locator'),
    
    # Playwright selector engines in strings
    (r'["\']css=', 'css= selector engine'),
    (r'["\']text=', 'text= selector engine'),
    (r'["\']id=', 'id= selector engine'),
    
    # Direct element manipulation
    (r'\.click\s*\(\s*\)\s*$', 'Direct .click() without page object - potential locator issue'),
    (r'\.fill\s*\(\s*["\']', '.fill() direct call - use page object methods'),
    (r'\.type\s*\(\s*["\']', '.type() direct call - use page object methods'),
]

# Allowed patterns (not considered hardcoded locators)
ALLOWED_LOCATOR_PATTERNS = [
    r'page\.keyboard\.',          # Keyboard actions are OK
    r'page\.wait_for_timeout',    # Timeout waits are OK
    r'page\.wait_for_url',        # URL waits are OK  
    r'page\.goto\(',              # Navigation is OK
    r'page\.reload\(',            # Reload is OK
    r'base_page\.open_url',       # Base page open_url is OK
    r'prop\.environment\.get',    # Config access is OK
    r'prop\.get\(',               # Config access is OK
    r'logger\.',                  # Logging is OK
    r'assert\s+',                 # Assertions are OK
    r'#\s*',                      # Comments are OK
]


class ValidationSeverity(Enum):
    """Severity levels for validation issues."""
    ERROR = "error"
    WARNING = "warning"
    INFO = "info"


@dataclass
class ValidationIssue:
    """Represents a single validation issue."""
    severity: ValidationSeverity
    category: str
    message: str
    file_path: Optional[str] = None
    line_number: Optional[int] = None
    
    def __str__(self):
        location = ""
        if self.file_path:
            location = f" in {self.file_path}"
            if self.line_number:
                location += f":{self.line_number}"
        return f"[{self.severity.value.upper()}] {self.category}: {self.message}{location}"


@dataclass
class ValidationResult:
    """Result of validation containing all issues found."""
    project_path: str
    issues: List[ValidationIssue] = field(default_factory=list)
    
    @property
    def is_valid(self) -> bool:
        """Project is valid if no errors found."""
        return not any(i.severity == ValidationSeverity.ERROR for i in self.issues)
    
    @property
    def errors(self) -> List[ValidationIssue]:
        """Get all error-level issues."""
        return [i for i in self.issues if i.severity == ValidationSeverity.ERROR]
    
    @property
    def warnings(self) -> List[ValidationIssue]:
        """Get all warning-level issues."""
        return [i for i in self.issues if i.severity == ValidationSeverity.WARNING]
    
    def add_issue(self, severity: ValidationSeverity, category: str, message: str, 
                  file_path: str = None, line_number: int = None):
        """Add a validation issue."""
        self.issues.append(ValidationIssue(severity, category, message, file_path, line_number))
    
    def add_error(self, category: str, message: str, file_path: str = None, line_number: int = None):
        """Add an error issue."""
        self.add_issue(ValidationSeverity.ERROR, category, message, file_path, line_number)
    
    def add_warning(self, category: str, message: str, file_path: str = None, line_number: int = None):
        """Add a warning issue."""
        self.add_issue(ValidationSeverity.WARNING, category, message, file_path, line_number)
    
    def add_info(self, category: str, message: str, file_path: str = None, line_number: int = None):
        """Add an info issue."""
        self.add_issue(ValidationSeverity.INFO, category, message, file_path, line_number)
    
    def summary(self) -> str:
        """Get a summary of validation results."""
        error_count = len(self.errors)
        warning_count = len(self.warnings)
        status = "PASSED" if self.is_valid else "FAILED"
        return f"Validation {status}: {error_count} errors, {warning_count} warnings"
    
    def __str__(self):
        lines = [f"Validation Result for: {self.project_path}", self.summary(), ""]
        for issue in self.issues:
            lines.append(str(issue))
        return "\n".join(lines)


class ArtifactValidator:
    """
    Validates generated project artifacts.
    
    Usage:
        validator = ArtifactValidator()
        result = validator.validate_project("/path/to/project")
        if not result.is_valid:
            print(result)
    """
    
    # Required directories for a valid project
    REQUIRED_DIRECTORIES = [
        'configuration/common',
        'configuration/environments',
        'features',
        'pagejsons_playwright',
        'pageobjects/pw_pages',
        'tests/step_defs',
    ]
    
    # Required files for a valid project (relative paths)
    REQUIRED_FILES = [
        'conftest.py',
        'pytest.ini',
        '__init__.py',
        'configuration/common/config.ini',
        'configuration/common/logger.ini',
        'tests/conftest.py',
        'tests/__init__.py',
        'pageobjects/__init__.py',
        'pageobjects/pw_pages/__init__.py',
        'tests/step_defs/__init__.py',
    ]
    
    # Pattern to find unsubstituted template variables
    UNSUBSTITUTED_VAR_PATTERN = re.compile(r'\$\{([A-Z_]+)\}')
    
    # Required keys in page JSON
    PAGE_JSON_REQUIRED_KEYS = ['pageName', 'operation', 'locators']
    LOCATOR_REQUIRED_KEYS = ['elementName', 'elementType', 'locatorIdentifierType', 
                             'locatorIdentifierValue', 'elementActionMethods', 
                             'elementVerificationMethods']
    
    def __init__(self):
        """Initialize the validator."""
        pass
    
    def validate_project(self, project_path: str) -> ValidationResult:
        """
        Validate all artifacts in a project.
        
        Args:
            project_path: Path to the project directory
            
        Returns:
            ValidationResult with all found issues
        """
        result = ValidationResult(project_path=project_path)
        project_dir = Path(project_path)
        
        if not project_dir.exists():
            result.add_error("structure", f"Project directory does not exist: {project_path}")
            return result
        
        # Run all validations
        self._validate_directory_structure(project_dir, result)
        self._validate_required_files(project_dir, result)
        self._validate_python_files(project_dir, result)
        self._validate_ini_files(project_dir, result)
        self._validate_page_jsons(project_dir, result)
        self._validate_feature_files(project_dir, result)
        self._validate_no_unsubstituted_vars(project_dir, result)
        
        # Cross-file validation
        self._validate_step_def_method_references(project_dir, result)
        
        logger.info(result.summary())
        return result
    
    def validate_file(self, file_path: str) -> ValidationResult:
        """
        Validate a single file.
        
        Args:
            file_path: Path to the file
            
        Returns:
            ValidationResult with issues for this file
        """
        result = ValidationResult(project_path=str(Path(file_path).parent))
        file_path = Path(file_path)
        
        if not file_path.exists():
            result.add_error("file", f"File does not exist: {file_path}")
            return result
        
        suffix = file_path.suffix.lower()
        
        if suffix == '.py':
            self._validate_single_python_file(file_path, result)
        elif suffix == '.ini':
            self._validate_single_ini_file(file_path, result)
        elif suffix == '.json':
            self._validate_single_json_file(file_path, result)
        elif suffix == '.feature':
            self._validate_single_feature_file(file_path, result)
        
        # Check for unsubstituted variables
        self._check_unsubstituted_vars(file_path, result)
        
        return result
    
    def _validate_directory_structure(self, project_dir: Path, result: ValidationResult) -> None:
        """Validate required directories exist."""
        for rel_dir in self.REQUIRED_DIRECTORIES:
            dir_path = project_dir / rel_dir
            if not dir_path.exists():
                result.add_error("structure", f"Required directory missing: {rel_dir}")
            elif not dir_path.is_dir():
                result.add_error("structure", f"Expected directory but found file: {rel_dir}")
    
    def _validate_required_files(self, project_dir: Path, result: ValidationResult) -> None:
        """Validate required files exist."""
        for rel_file in self.REQUIRED_FILES:
            file_path = project_dir / rel_file
            if not file_path.exists():
                result.add_error("structure", f"Required file missing: {rel_file}")
            elif not file_path.is_file():
                result.add_error("structure", f"Expected file but found directory: {rel_file}")
        
        # Check for at least one environment file
        env_dir = project_dir / 'configuration' / 'environments'
        if env_dir.exists():
            env_files = list(env_dir.glob('*.ini'))
            if not env_files:
                result.add_error("structure", "No environment configuration files found")
    
    def _validate_python_files(self, project_dir: Path, result: ValidationResult) -> None:
        """Validate Python syntax in all .py files."""
        for py_file in project_dir.rglob('*.py'):
            self._validate_single_python_file(py_file, result)
    
    def _validate_single_python_file(self, file_path: Path, result: ValidationResult) -> None:
        """Validate a single Python file."""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # Check syntax by parsing
            ast.parse(content)
            
            # Check for common issues
            if not content.strip():
                result.add_warning("content", "File is empty", str(file_path))
            
        except SyntaxError as e:
            result.add_error("syntax", f"Python syntax error: {e.msg}", str(file_path), e.lineno)
        except Exception as e:
            result.add_error("file", f"Error reading file: {e}", str(file_path))
    
    def _validate_ini_files(self, project_dir: Path, result: ValidationResult) -> None:
        """Validate INI file syntax."""
        for ini_file in project_dir.rglob('*.ini'):
            self._validate_single_ini_file(ini_file, result)
    
    def _validate_single_ini_file(self, file_path: Path, result: ValidationResult) -> None:
        """Validate a single INI file."""
        try:
            config = configparser.ConfigParser()
            config.read(file_path, encoding='utf-8')
            
            # Check file has sections
            if not config.sections() and file_path.name != 'pytest.ini':
                # pytest.ini uses [pytest] which is handled differently
                with open(file_path, 'r', encoding='utf-8') as f:
                    content = f.read()
                if '[' not in content:
                    result.add_warning("content", "INI file has no sections", str(file_path))
                    
        except configparser.Error as e:
            result.add_error("syntax", f"INI syntax error: {e}", str(file_path))
        except Exception as e:
            result.add_error("file", f"Error reading file: {e}", str(file_path))
    
    def _validate_page_jsons(self, project_dir: Path, result: ValidationResult) -> None:
        """Validate page JSON files."""
        json_dir = project_dir / 'pagejsons_playwright'
        if not json_dir.exists():
            return
        
        for json_file in json_dir.glob('*.json'):
            self._validate_single_json_file(json_file, result)
    
    def _validate_single_json_file(self, file_path: Path, result: ValidationResult) -> None:
        """Validate a single JSON file (page JSON)."""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            if not content.strip():
                result.add_warning("content", "JSON file is empty", str(file_path))
                return
            
            data = json.loads(content)
            
            # Validate page JSON structure
            if isinstance(data, list):
                for idx, page in enumerate(data):
                    self._validate_page_json_structure(page, file_path, result, idx)
            elif isinstance(data, dict):
                self._validate_page_json_structure(data, file_path, result)
            else:
                result.add_error("schema", "Page JSON must be object or array", str(file_path))
                
        except json.JSONDecodeError as e:
            result.add_error("syntax", f"JSON syntax error: {e.msg}", str(file_path), e.lineno)
        except Exception as e:
            result.add_error("file", f"Error reading file: {e}", str(file_path))
    
    def _validate_page_json_structure(self, page: dict, file_path: Path, 
                                       result: ValidationResult, index: int = None) -> None:
        """Validate structure of a page JSON object."""
        location = f" (index {index})" if index is not None else ""
        
        # Check required keys
        for key in self.PAGE_JSON_REQUIRED_KEYS:
            if key not in page:
                result.add_error("schema", f"Missing required key '{key}'{location}", str(file_path))
        
        # Validate locators
        locators = page.get('locators', [])
        if not isinstance(locators, list):
            result.add_error("schema", f"'locators' must be an array{location}", str(file_path))
            return
        
        for loc_idx, locator in enumerate(locators):
            element_name = locator.get('elementName', f'locator_{loc_idx}')
            
            for key in self.LOCATOR_REQUIRED_KEYS:
                if key not in locator:
                    result.add_warning("schema", 
                        f"Locator '{element_name}' missing key '{key}'{location}", str(file_path))
            
            # Validate element type
            element_type = locator.get('elementType', '')
            if element_type and element_type not in VALID_ELEMENT_TYPES:
                result.add_error("method_ref", 
                    f"Unknown element type '{element_type}' for '{element_name}'{location}", 
                    str(file_path))
                continue  # Skip method validation if element type is invalid
            
            # Validate action methods
            action_methods_str = locator.get('elementActionMethods', '')
            if action_methods_str and element_type:
                self._validate_action_methods(
                    element_type, element_name, action_methods_str, 
                    file_path, result, location
                )
            
            # Validate verification methods
            verification_methods_str = locator.get('elementVerificationMethods', '')
            if verification_methods_str and element_type:
                self._validate_verification_methods(
                    element_type, element_name, verification_methods_str,
                    file_path, result, location
                )
    
    def _validate_action_methods(self, element_type: str, element_name: str, 
                                  methods_str: str, file_path: Path, 
                                  result: ValidationResult, location: str) -> None:
        """Validate action methods against framework constants."""
        valid_methods = VALID_ACTION_METHODS.get(element_type, set())
        methods = [m.strip() for m in methods_str.split(',') if m.strip()]
        
        for method in methods:
            if method not in valid_methods:
                # Check if it's valid for ANY element type (might be intentional)
                all_valid = set()
                for v in VALID_ACTION_METHODS.values():
                    all_valid.update(v)
                
                if method not in all_valid:
                    result.add_error("method_ref", 
                        f"Invalid action method '{method}' for '{element_name}' "
                        f"(type: {element_type}). Method does not exist in framework.{location}",
                        str(file_path))
                else:
                    result.add_warning("method_ref",
                        f"Action method '{method}' for '{element_name}' is not typically "
                        f"used with {element_type}. Valid methods: {', '.join(sorted(valid_methods))}{location}",
                        str(file_path))
    
    def _validate_verification_methods(self, element_type: str, element_name: str,
                                        methods_str: str, file_path: Path,
                                        result: ValidationResult, location: str) -> None:
        """Validate verification methods against framework constants."""
        valid_methods = VALID_VERIFICATION_METHODS.get(element_type, set())
        methods = [m.strip() for m in methods_str.split(',') if m.strip()]
        
        for method in methods:
            if method not in valid_methods:
                # Check if it's valid for ANY element type
                all_valid = set()
                for v in VALID_VERIFICATION_METHODS.values():
                    all_valid.update(v)
                
                if method not in all_valid:
                    result.add_error("method_ref",
                        f"Invalid verification method '{method}' for '{element_name}' "
                        f"(type: {element_type}). Method does not exist in framework.{location}",
                        str(file_path))
                else:
                    result.add_warning("method_ref",
                        f"Verification method '{method}' for '{element_name}' is not typically "
                        f"used with {element_type}. Valid methods: {', '.join(sorted(valid_methods))}{location}",
                        str(file_path))
    
    def _validate_feature_files(self, project_dir: Path, result: ValidationResult) -> None:
        """Validate feature files."""
        features_dir = project_dir / 'features'
        if not features_dir.exists():
            return
        
        for feature_file in features_dir.glob('*.feature'):
            self._validate_single_feature_file(feature_file, result)
    
    def _validate_single_feature_file(self, file_path: Path, result: ValidationResult) -> None:
        """Validate a single feature file."""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            if not content.strip():
                result.add_warning("content", "Feature file is empty", str(file_path))
                return
            
            lines = content.split('\n')
            has_feature = False
            has_scenario = False
            
            for line_num, line in enumerate(lines, 1):
                stripped = line.strip()
                
                if stripped.startswith('Feature:'):
                    has_feature = True
                elif stripped.startswith(('Scenario:', 'Scenario Outline:')):
                    has_scenario = True
                
                # Check for common issues
                if stripped.startswith(('Given ', 'When ', 'Then ', 'And ', 'But ')):
                    # Valid step
                    pass
            
            if not has_feature:
                result.add_error("syntax", "Feature file missing 'Feature:' declaration", str(file_path))
            
            if not has_scenario:
                result.add_warning("content", "Feature file has no scenarios", str(file_path))
                
        except Exception as e:
            result.add_error("file", f"Error reading file: {e}", str(file_path))
    
    def _validate_no_unsubstituted_vars(self, project_dir: Path, result: ValidationResult) -> None:
        """Check for unsubstituted template variables in all files."""
        # Skip binary files and common non-template files
        skip_extensions = {'.pyc', '.pyo', '.so', '.dll', '.png', '.jpg', '.gif', '.ico'}
        
        for file_path in project_dir.rglob('*'):
            if file_path.is_file() and file_path.suffix.lower() not in skip_extensions:
                self._check_unsubstituted_vars(file_path, result)
    
    def _check_unsubstituted_vars(self, file_path: Path, result: ValidationResult) -> None:
        """Check a single file for unsubstituted template variables."""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            matches = self.UNSUBSTITUTED_VAR_PATTERN.findall(content)
            if matches:
                unique_vars = set(matches)
                result.add_error("template", 
                    f"Unsubstituted variables found: {', '.join(unique_vars)}", 
                    str(file_path))
                    
        except UnicodeDecodeError:
            # Binary file, skip
            pass
        except Exception as e:
            logger.debug(f"Could not check file {file_path}: {e}")
    
    def _validate_step_def_method_references(self, project_dir: Path, result: ValidationResult) -> None:
        """
        Validate that step definitions reference methods that exist in Page Objects.
        """
        # Get all Page Object methods
        page_objects_dir = project_dir / 'pageobjects' / 'pw_pages'
        if not page_objects_dir.exists():
            return
        
        # Build a map of page object class -> available methods
        page_object_methods: Dict[str, Set[str]] = {}
        
        for po_file in page_objects_dir.glob('*.py'):
            if po_file.name.startswith('__'):
                continue
            
            methods = self._extract_methods_from_python_file(po_file)
            if methods:
                class_name = po_file.stem  # e.g., LoginPage
                page_object_methods[class_name] = methods
        
        if not page_object_methods:
            return
        
        # Check step definitions for method calls
        step_defs_dir = project_dir / 'tests' / 'step_defs'
        if not step_defs_dir.exists():
            return
        
        for step_file in step_defs_dir.glob('test_*_steps.py'):
            self._validate_step_def_file(step_file, page_object_methods, result)
    
    def _extract_methods_from_python_file(self, file_path: Path) -> Set[str]:
        """Extract all method names from a Python file."""
        methods = set()
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            tree = ast.parse(content)
            
            for node in ast.walk(tree):
                if isinstance(node, ast.ClassDef):
                    for item in node.body:
                        if isinstance(item, ast.FunctionDef):
                            if not item.name.startswith('_'):  # Skip private methods
                                methods.add(item.name)
        except Exception as e:
            logger.debug(f"Could not extract methods from {file_path}: {e}")
        
        return methods
    
    def _validate_no_hardcoded_locators(self, step_file: Path, content: str, 
                                        result: ValidationResult) -> None:
        """
        Validate that step definitions do NOT contain hardcoded locators.
        
        All locators MUST be defined in Page JSON files and accessed through
        Page Object methods. This ensures:
        - Maintainability (locators in one place)
        - Consistency (all locators follow same format)
        - Testability (locators can be validated)
        
        FORBIDDEN patterns:
        - page.locator("...") 
        - page.get_by_role("...")
        - CSS selectors in strings ("#id", ".class", "[data-...]")
        - XPath expressions ("//...")
        - Direct fill/type/click calls with selectors
        
        ALLOWED patterns:
        - page_object.click_btn_element()
        - page_object.input_text_tb_field("value")
        - page.keyboard.press("Enter")
        - page.wait_for_timeout(1000)
        """
        lines = content.split('\n')
        
        for line_num, line in enumerate(lines, start=1):
            # Skip empty lines and pure comments
            stripped = line.strip()
            if not stripped or stripped.startswith('#'):
                continue
            
            # Skip import statements
            if stripped.startswith('import ') or stripped.startswith('from '):
                continue
            
            # Check if line matches any allowed pattern
            is_allowed = False
            for allowed_pattern in ALLOWED_LOCATOR_PATTERNS:
                if re.search(allowed_pattern, line):
                    is_allowed = True
                    break
            
            if is_allowed:
                continue
            
            # Check for forbidden hardcoded locator patterns
            for pattern, description in HARDCODED_LOCATOR_PATTERNS:
                if re.search(pattern, line, re.IGNORECASE):
                    result.add_error(
                        "hardcoded_locator",
                        f"Line {line_num}: Hardcoded locator detected ({description}). "
                        f"All locators MUST be in Page JSON, accessed via Page Object methods. "
                        f"Line: {stripped[:80]}{'...' if len(stripped) > 80 else ''}",
                        str(step_file)
                    )
                    break  # One error per line is enough
    
    def _validate_step_def_file(self, step_file: Path, 
                                 page_object_methods: Dict[str, Set[str]],
                                 result: ValidationResult) -> None:
        """Validate method calls in a step definition file."""
        try:
            with open(step_file, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # Check for hardcoded locators FIRST
            self._validate_no_hardcoded_locators(step_file, content, result)
            
            tree = ast.parse(content)
            
            # Find imports to map variable names to page objects
            var_to_class: Dict[str, str] = {}
            
            for node in ast.walk(tree):
                # Track imports like: from ...LoginPage import LoginPage
                if isinstance(node, ast.ImportFrom):
                    for alias in node.names:
                        class_name = alias.asname if alias.asname else alias.name
                        var_to_class[class_name.lower()] = alias.name
            
            # Find fixture parameter names that might be page objects
            # e.g., def step(login_page): login_page.click_btn_...
            for node in ast.walk(tree):
                if isinstance(node, ast.FunctionDef):
                    # Get parameter names
                    param_names = [arg.arg for arg in node.args.args]
                    
                    # Check method calls in function body
                    for body_node in ast.walk(node):
                        if isinstance(body_node, ast.Call):
                            if isinstance(body_node.func, ast.Attribute):
                                # e.g., login_page.click_btn_login()
                                if isinstance(body_node.func.value, ast.Name):
                                    var_name = body_node.func.value.id
                                    method_name = body_node.func.attr
                                    
                                    # Try to match variable to page object
                                    # Common patterns: login_page -> LoginPage
                                    possible_class = self._var_to_class_name(var_name)
                                    
                                    if possible_class in page_object_methods:
                                        available_methods = page_object_methods[possible_class]
                                        if method_name not in available_methods:
                                            result.add_error("method_ref",
                                                f"Method '{method_name}' called on '{var_name}' "
                                                f"does not exist in {possible_class}",
                                                str(step_file))
                                    
        except SyntaxError:
            # Already reported by Python syntax validation
            pass
        except Exception as e:
            logger.debug(f"Could not validate step def {step_file}: {e}")
    
    def _var_to_class_name(self, var_name: str) -> str:
        """
        Convert variable name to class name.
        e.g., login_page -> LoginPage, accounts_list_page -> AccountsListPage
        """
        # Remove common suffixes
        name = var_name
        if name.endswith('_page'):
            name = name[:-5]
        
        # Convert snake_case to PascalCase
        parts = name.split('_')
        class_name = ''.join(part.capitalize() for part in parts) + 'Page'
        
        return class_name


def validate_project(project_path: str) -> ValidationResult:
    """
    Convenience function to validate a project.
    
    Args:
        project_path: Path to the project directory
        
    Returns:
        ValidationResult
    """
    validator = ArtifactValidator()
    return validator.validate_project(project_path)


def validate_file(file_path: str) -> ValidationResult:
    """
    Convenience function to validate a single file.
    
    Args:
        file_path: Path to the file
        
    Returns:
        ValidationResult
    """
    validator = ArtifactValidator()
    return validator.validate_file(file_path)
