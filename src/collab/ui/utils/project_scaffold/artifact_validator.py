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
"""
import os
import re
import ast
import json
import logging
import configparser
from pathlib import Path
from typing import Dict, List, Optional, Tuple
from dataclasses import dataclass, field
from enum import Enum

logger = logging.getLogger(__name__)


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
            for key in self.LOCATOR_REQUIRED_KEYS:
                if key not in locator:
                    result.add_warning("schema", 
                        f"Locator {loc_idx} missing key '{key}'{location}", str(file_path))
            
            # Validate element type
            element_type = locator.get('elementType', '')
            valid_types = ['TextBox', 'Link', 'Button', 'Image', 'CheckBox', 'RadioButton',
                          'DropDown', 'ComboBox', 'TextArea', 'Iframe', 'Label', 'Div',
                          'ListBox', 'Option', 'MenuItem', 'Menu', 'Tab', 'TabPanel',
                          'Dialog', 'Grid', 'GridCell', 'Tree', 'TreeItem', 'Slider',
                          'Spinner', 'Alert', 'Tooltip']
            if element_type and element_type not in valid_types:
                result.add_warning("schema", 
                    f"Unknown element type '{element_type}' in locator {loc_idx}{location}", 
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
