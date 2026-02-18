"""
Artifact Validator for Pure Pytest Projects

Validates:
- Directory structure (no BDD artifacts required)
- Single conftest.py in tests/ only (no root conftest.py)
- Page JSON schema and method references
- Test file POM method calls against generated Page Objects
- No hardcoded locators in test files
- Python/INI/JSON syntax
- Config file completeness
"""
import os
import re
import ast
import json
import logging
import configparser
from pathlib import Path
from typing import Dict, List, Optional, Set
from dataclasses import dataclass, field
from enum import Enum

logger = logging.getLogger(__name__)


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

VALID_ELEMENT_TYPES = set(VALID_ACTION_METHODS.keys())

HARDCODED_LOCATOR_PATTERNS = [
    (r'\.locator\s*\(\s*["\']', 'page.locator() with selector'),
    (r'\.query_selector\s*\(\s*["\']', 'query_selector()'),
    (r'\.get_by_role\s*\(\s*["\']', 'get_by_role()'),
    (r'\.get_by_text\s*\(\s*["\']', 'get_by_text()'),
    (r'\.get_by_label\s*\(\s*["\']', 'get_by_label()'),
    (r'\.get_by_placeholder\s*\(\s*["\']', 'get_by_placeholder()'),
    (r'\.get_by_test_id\s*\(\s*["\']', 'get_by_test_id()'),
    (r'\.get_by_alt_text\s*\(\s*["\']', 'get_by_alt_text()'),
    (r'\.get_by_title\s*\(\s*["\']', 'get_by_title()'),
    (r'["\']//[a-zA-Z]', 'XPath expression'),
    (r'\.fill\s*\(\s*["\']', '.fill() direct call'),
    (r'\.type\s*\(\s*["\']', '.type() direct call'),
]

ALLOWED_LINE_PATTERNS = [
    r'page\.keyboard\.',
    r'page\.wait_for_timeout',
    r'page\.wait_for_url',
    r'page\.wait_for_load_state',
    r'page\.goto\(',
    r'page\.reload\(',
    r'page\.url',
    r'page\.content\(',
    r'prop\.',
    r'logger\.',
    r'assert\s+',
]


class Severity(Enum):
    ERROR = "ERROR"
    WARNING = "WARNING"
    INFO = "INFO"


@dataclass
class Issue:
    severity: Severity
    category: str
    message: str
    file_path: Optional[str] = None
    line_number: Optional[int] = None

    def __str__(self):
        loc = f" in {self.file_path}" if self.file_path else ""
        if self.line_number:
            loc += f":{self.line_number}"
        return f"[{self.severity.value}] {self.category}: {self.message}{loc}"


@dataclass
class ValidationResult:
    project_path: str
    issues: List[Issue] = field(default_factory=list)

    @property
    def is_valid(self) -> bool:
        return not any(i.severity == Severity.ERROR for i in self.issues)

    @property
    def errors(self) -> List[Issue]:
        return [i for i in self.issues if i.severity == Severity.ERROR]

    @property
    def warnings(self) -> List[Issue]:
        return [i for i in self.issues if i.severity == Severity.WARNING]

    def add_error(self, category: str, message: str, file_path: str = None, line_number: int = None):
        self.issues.append(Issue(Severity.ERROR, category, message, file_path, line_number))

    def add_warning(self, category: str, message: str, file_path: str = None, line_number: int = None):
        self.issues.append(Issue(Severity.WARNING, category, message, file_path, line_number))

    def add_info(self, category: str, message: str, file_path: str = None, line_number: int = None):
        self.issues.append(Issue(Severity.INFO, category, message, file_path, line_number))

    def summary(self) -> str:
        status = "PASSED" if self.is_valid else "FAILED"
        return f"Validation {status}: {len(self.errors)} errors, {len(self.warnings)} warnings"

    def __str__(self):
        lines = [f"Validation Result for: {self.project_path}", self.summary(), ""]
        for issue in self.issues:
            lines.append(str(issue))
        return "\n".join(lines)


class PytestArtifactValidator:
    """
    Validates pytest project artifacts (no BDD).

    Key differences from BDD validator:
    - No features/ or tests/step_defs/ required
    - Only ONE conftest.py at tests/conftest.py (no root conftest.py)
    - Validates test_*.py files instead of step definitions
    """

    REQUIRED_DIRS = [
        'configuration/common',
        'configuration/environments',
        'pagejsons_playwright',
        'pageobjects/pw_pages',
        'tests',
    ]

    REQUIRED_FILES = [
        'pytest.ini',
        'configuration/common/config.ini',
        'configuration/common/logger.ini',
        'tests/conftest.py',
    ]

    PAGE_JSON_REQUIRED_KEYS = ['pageName', 'operation', 'locators']
    LOCATOR_REQUIRED_KEYS = [
        'elementName', 'elementType', 'locatorIdentifierType',
        'locatorIdentifierValue', 'elementActionMethods', 'elementVerificationMethods'
    ]

    CONFIG_REQUIRED_SECTIONS = {
        'config.ini': ['urls', 'credentials'],
    }

    CONFIG_REQUIRED_KEYS = {
        'urls': ['test.baseURI'],
        'credentials': ['username', 'password'],
    }

    def validate_project(self, project_path: str) -> ValidationResult:
        result = ValidationResult(project_path=project_path)
        project_dir = Path(project_path)

        if not project_dir.exists():
            result.add_error("structure", f"Project directory does not exist: {project_path}")
            return result

        self._check_directories(project_dir, result)
        self._check_required_files(project_dir, result)
        self._check_conftest_placement(project_dir, result)
        self._check_no_bdd_artifacts(project_dir, result)
        self._check_config_completeness(project_dir, result)
        self._check_python_syntax(project_dir, result)
        self._check_ini_syntax(project_dir, result)
        self._check_page_jsons(project_dir, result)
        self._check_test_files(project_dir, result)

        logger.info(result.summary())
        return result

    # ── Structure checks ──

    def _check_directories(self, project_dir: Path, result: ValidationResult):
        for d in self.REQUIRED_DIRS:
            path = project_dir / d
            if not path.is_dir():
                result.add_error("structure", f"Required directory missing: {d}")

    def _check_required_files(self, project_dir: Path, result: ValidationResult):
        for f in self.REQUIRED_FILES:
            path = project_dir / f
            if not path.is_file():
                result.add_error("structure", f"Required file missing: {f}")

        env_dir = project_dir / 'configuration' / 'environments'
        if env_dir.is_dir() and not list(env_dir.glob('*.ini')):
            result.add_error("structure", "No environment config files in configuration/environments/")

    def _check_conftest_placement(self, project_dir: Path, result: ValidationResult):
        """Ensure only tests/conftest.py exists, not a root conftest.py."""
        root_conftest = project_dir / 'conftest.py'
        tests_conftest = project_dir / 'tests' / 'conftest.py'

        if root_conftest.is_file() and tests_conftest.is_file():
            result.add_error(
                "conftest",
                "Duplicate conftest.py found at project root AND tests/. "
                "Only tests/conftest.py should exist. Root conftest.py causes "
                "wrong PROJECT_DIR resolution (goes up 2 levels instead of 1).",
                str(root_conftest)
            )
        elif root_conftest.is_file() and not tests_conftest.is_file():
            result.add_warning(
                "conftest",
                "conftest.py is at project root instead of tests/. "
                "Move to tests/conftest.py for correct PROJECT_DIR resolution.",
                str(root_conftest)
            )

        if tests_conftest.is_file():
            self._check_conftest_project_dir(tests_conftest, result)

    def _check_conftest_project_dir(self, conftest_path: Path, result: ValidationResult):
        """Verify conftest.py computes PROJECT_DIR correctly."""
        try:
            content = conftest_path.read_text(encoding='utf-8')
            if 'os.path.dirname(os.path.dirname(os.path.dirname(' in content:
                result.add_error(
                    "conftest",
                    "PROJECT_DIR uses 3+ dirname() calls — likely resolves too high. "
                    "tests/conftest.py should use exactly 2: dirname(dirname(abspath(__file__)))",
                    str(conftest_path)
                )
        except Exception:
            pass

    def _check_no_bdd_artifacts(self, project_dir: Path, result: ValidationResult):
        """Warn if BDD artifacts are present in a pytest project."""
        bdd_indicators = [
            ('features', '*.feature', 'Feature files'),
            ('tests/step_defs', '*.py', 'Step definition files'),
        ]
        for directory, pattern, description in bdd_indicators:
            d = project_dir / directory
            if d.is_dir():
                files = list(d.glob(pattern))
                if files:
                    result.add_warning(
                        "bdd_artifact",
                        f"{description} found in {directory}/ — this is a pure pytest project. "
                        "Remove BDD artifacts or use the BDD validator instead."
                    )

        for py_file in (project_dir / 'tests').rglob('*.py'):
            if py_file.name == 'conftest.py' or py_file.name.startswith('__'):
                continue
            try:
                content = py_file.read_text(encoding='utf-8')
                if 'from pytest_bdd' in content or 'import pytest_bdd' in content:
                    result.add_error(
                        "bdd_artifact",
                        "pytest_bdd import found in test file — use pure pytest (class TestX / def test_*)",
                        str(py_file)
                    )
            except Exception:
                pass

    # ── Config checks ──

    def _check_config_completeness(self, project_dir: Path, result: ValidationResult):
        """Verify config.ini has required sections and keys."""
        config_path = project_dir / 'configuration' / 'common' / 'config.ini'
        if not config_path.is_file():
            return

        try:
            config = configparser.RawConfigParser()
            config.read(config_path, encoding='utf-8')

            for section, keys in self.CONFIG_REQUIRED_KEYS.items():
                if not config.has_section(section):
                    result.add_error("config", f"config.ini missing section [{section}]", str(config_path))
                    continue
                for key in keys:
                    if not config.has_option(section, key):
                        result.add_error("config", f"config.ini missing key '{key}' in [{section}]", str(config_path))
                    else:
                        val = config.get(section, key)
                        if not val or val.startswith('${'):
                            result.add_warning("config", f"config.ini key '{key}' in [{section}] looks unconfigured: '{val}'", str(config_path))
        except Exception as e:
            result.add_error("config", f"Error reading config.ini: {e}", str(config_path))

    # ── Syntax checks ──

    def _check_python_syntax(self, project_dir: Path, result: ValidationResult):
        for py_file in project_dir.rglob('*.py'):
            if 'browser_profile' in str(py_file) or '.pytest_cache' in str(py_file):
                continue
            try:
                content = py_file.read_text(encoding='utf-8')
                ast.parse(content)
                if not content.strip():
                    result.add_warning("syntax", "File is empty", str(py_file))
            except SyntaxError as e:
                result.add_error("syntax", f"Python syntax error: {e.msg}", str(py_file), e.lineno)
            except Exception as e:
                result.add_error("syntax", f"Error reading file: {e}", str(py_file))

    def _check_ini_syntax(self, project_dir: Path, result: ValidationResult):
        for ini_file in project_dir.rglob('*.ini'):
            try:
                config = configparser.ConfigParser()
                config.read(ini_file, encoding='utf-8')
            except configparser.Error as e:
                result.add_error("syntax", f"INI syntax error: {e}", str(ini_file))

    # ── Page JSON checks ──

    def _check_page_jsons(self, project_dir: Path, result: ValidationResult):
        json_dir = project_dir / 'pagejsons_playwright'
        if not json_dir.is_dir():
            return

        json_files = list(json_dir.glob('*.json'))
        if not json_files:
            result.add_warning("page_json", "No page JSON files found in pagejsons_playwright/")
            return

        for json_file in json_files:
            self._check_single_page_json(json_file, result)

    def _check_single_page_json(self, file_path: Path, result: ValidationResult):
        try:
            data = json.loads(file_path.read_text(encoding='utf-8'))
        except json.JSONDecodeError as e:
            result.add_error("syntax", f"JSON syntax error: {e.msg}", str(file_path), e.lineno)
            return
        except Exception as e:
            result.add_error("syntax", f"Error reading: {e}", str(file_path))
            return

        if isinstance(data, list):
            data = data[0] if data else {}

        for key in self.PAGE_JSON_REQUIRED_KEYS:
            if key not in data:
                result.add_error("page_json", f"Missing required key '{key}'", str(file_path))

        page_name = data.get('pageName', '')
        expected_filename = f"{page_name}.json"
        if file_path.name != expected_filename:
            result.add_warning("page_json", f"Filename '{file_path.name}' doesn't match pageName '{page_name}'", str(file_path))

        for idx, loc in enumerate(data.get('locators', [])):
            elem_name = loc.get('elementName', f'locator_{idx}')
            for key in self.LOCATOR_REQUIRED_KEYS:
                if key not in loc:
                    result.add_error("page_json", f"Locator '{elem_name}' missing key '{key}'", str(file_path))

            elem_type = loc.get('elementType', '')
            if elem_type and elem_type not in VALID_ELEMENT_TYPES:
                result.add_error("page_json", f"Unknown element type '{elem_type}' for '{elem_name}'", str(file_path))
                continue

            action_str = loc.get('elementActionMethods', '')
            if action_str and elem_type:
                valid = VALID_ACTION_METHODS.get(elem_type, set())
                for m in (x.strip() for x in action_str.split(',') if x.strip()):
                    if m not in valid:
                        all_valid = {v for s in VALID_ACTION_METHODS.values() for v in s}
                        level = "warning" if m in all_valid else "error"
                        msg = f"Action method '{m}' not valid for {elem_type} '{elem_name}'"
                        if level == "error":
                            result.add_error("page_json", msg, str(file_path))
                        else:
                            result.add_warning("page_json", msg, str(file_path))

            ver_str = loc.get('elementVerificationMethods', '')
            if ver_str and elem_type:
                valid = VALID_VERIFICATION_METHODS.get(elem_type, set())
                for m in (x.strip() for x in ver_str.split(',') if x.strip()):
                    if m not in valid:
                        all_valid = {v for s in VALID_VERIFICATION_METHODS.values() for v in s}
                        level = "warning" if m in all_valid else "error"
                        msg = f"Verification method '{m}' not valid for {elem_type} '{elem_name}'"
                        if level == "error":
                            result.add_error("page_json", msg, str(file_path))
                        else:
                            result.add_warning("page_json", msg, str(file_path))

    # ── Test file checks ──

    def _check_test_files(self, project_dir: Path, result: ValidationResult):
        """Validate test_*.py files: POM method calls and no hardcoded locators."""
        tests_dir = project_dir / 'tests'
        if not tests_dir.is_dir():
            return

        test_files = list(tests_dir.glob('test_*.py'))
        if not test_files:
            result.add_warning("test_file", "No test_*.py files found in tests/")
            return

        pom_methods = self._build_pom_method_map(project_dir)

        for tf in test_files:
            self._check_single_test_file(tf, pom_methods, result)

    def _build_pom_method_map(self, project_dir: Path) -> Dict[str, Set[str]]:
        """Build class_name -> {method_names} map from POM files."""
        pom_dir = project_dir / 'pageobjects' / 'pw_pages'
        methods_map: Dict[str, Set[str]] = {}
        if not pom_dir.is_dir():
            return methods_map

        for pom_file in pom_dir.glob('*.py'):
            if pom_file.name.startswith('__'):
                continue
            try:
                tree = ast.parse(pom_file.read_text(encoding='utf-8'))
                for node in ast.walk(tree):
                    if isinstance(node, ast.ClassDef):
                        methods = {
                            item.name for item in node.body
                            if isinstance(item, ast.FunctionDef) and not item.name.startswith('_')
                        }
                        methods_map[node.name] = methods
            except Exception:
                pass
        return methods_map

    def _check_single_test_file(self, test_file: Path, pom_methods: Dict[str, Set[str]],
                                 result: ValidationResult):
        try:
            content = test_file.read_text(encoding='utf-8')
        except Exception as e:
            result.add_error("test_file", f"Cannot read: {e}", str(test_file))
            return

        self._check_no_hardcoded_locators(test_file, content, result)
        self._check_pom_method_calls(test_file, content, pom_methods, result)

    def _check_no_hardcoded_locators(self, test_file: Path, content: str, result: ValidationResult):
        for line_num, line in enumerate(content.split('\n'), start=1):
            stripped = line.strip()
            if not stripped or stripped.startswith('#') or stripped.startswith(('import ', 'from ')):
                continue

            if any(re.search(p, line) for p in ALLOWED_LINE_PATTERNS):
                continue

            for pattern, description in HARDCODED_LOCATOR_PATTERNS:
                if re.search(pattern, line, re.IGNORECASE):
                    result.add_error(
                        "hardcoded_locator",
                        f"Hardcoded locator ({description}). Use POM methods instead. "
                        f"Line: {stripped[:100]}",
                        str(test_file), line_num
                    )
                    break

    def _check_pom_method_calls(self, test_file: Path, content: str,
                                 pom_methods: Dict[str, Set[str]], result: ValidationResult):
        """Check that method calls on POM objects reference existing methods."""
        if not pom_methods:
            return

        try:
            tree = ast.parse(content)
        except SyntaxError:
            return

        import_map: Dict[str, str] = {}
        for node in ast.walk(tree):
            if isinstance(node, ast.ImportFrom) and node.module:
                for alias in node.names:
                    name = alias.asname or alias.name
                    import_map[name] = alias.name

        for node in ast.walk(tree):
            if not isinstance(node, ast.Call):
                continue
            func = node.func
            if not isinstance(func, ast.Attribute) or not isinstance(func.value, ast.Name):
                continue

            var_name = func.value.id
            method_name = func.attr

            matched_class = self._resolve_pom_class(var_name, import_map, pom_methods)
            if matched_class and method_name not in pom_methods[matched_class]:
                result.add_error(
                    "method_ref",
                    f"Method '{method_name}' does not exist in {matched_class}. "
                    f"Check pageobjects/pw_pages/{matched_class}.py for available methods.",
                    str(test_file)
                )

    def _resolve_pom_class(self, var_name: str, import_map: Dict[str, str],
                            pom_methods: Dict[str, Set[str]]) -> Optional[str]:
        """Try to resolve a variable name to a known POM class."""
        for imported_name, class_name in import_map.items():
            if class_name in pom_methods:
                snake = self._to_snake(class_name)
                if var_name == snake or var_name == imported_name.lower():
                    return class_name

        guessed = self._snake_to_pascal(var_name)
        if guessed in pom_methods:
            return guessed

        return None

    @staticmethod
    def _to_snake(pascal: str) -> str:
        """LoginPage -> login_page"""
        s = re.sub(r'([A-Z])', r'_\1', pascal).lstrip('_').lower()
        return s

    @staticmethod
    def _snake_to_pascal(snake: str) -> str:
        """login_page -> LoginPage, opp_edit -> OppEdit"""
        return ''.join(w.capitalize() for w in snake.split('_'))


def validate_project(project_path: str) -> ValidationResult:
    return PytestArtifactValidator().validate_project(project_path)


def validate_file(file_path: str) -> ValidationResult:
    """Validate a single file (page JSON, Python, or INI)."""
    result = ValidationResult(project_path=str(Path(file_path).parent))
    path = Path(file_path)
    if not path.exists():
        result.add_error("file", f"File does not exist: {file_path}")
        return result

    validator = PytestArtifactValidator()
    if path.suffix == '.json':
        validator._check_single_page_json(path, result)
    elif path.suffix == '.py':
        try:
            content = path.read_text(encoding='utf-8')
            ast.parse(content)
        except SyntaxError as e:
            result.add_error("syntax", f"Python syntax error: {e.msg}", str(path), e.lineno)
    elif path.suffix == '.ini':
        try:
            configparser.ConfigParser().read(path, encoding='utf-8')
        except configparser.Error as e:
            result.add_error("syntax", f"INI syntax error: {e}", str(path))
    return result


if __name__ == '__main__':
    import sys
    if len(sys.argv) > 1:
        target = sys.argv[1]
        if os.path.isdir(target):
            r = validate_project(target)
        else:
            r = validate_file(target)
        print(r)
        sys.exit(0 if r.is_valid else 1)
    else:
        r = validate_project('.')
        print(r)
        sys.exit(0 if r.is_valid else 1)
