"""
Project Scaffold Manager

Creates new Playwright BDD test projects from templates with variable substitution.
Handles both new project creation and existing project detection.
"""
import os
import shutil
import logging
from string import Template
from typing import Dict, List, Optional, Tuple
from pathlib import Path
from dataclasses import dataclass
from enum import Enum

logger = logging.getLogger(__name__)

# Import validator (deferred to avoid circular imports)
def _get_validator():
    from collab.ui.utils.project_scaffold.artifact_validator import ArtifactValidator
    return ArtifactValidator()


class ProjectStatus(Enum):
    """Status of a project directory."""
    NOT_EXISTS = "not_exists"
    EXISTS_VALID = "exists_valid"
    EXISTS_INVALID = "exists_invalid"
    EXISTS_PARTIAL = "exists_partial"


@dataclass
class ProjectInfo:
    """Information about an existing or potential project."""
    path: str
    status: ProjectStatus
    exists: bool
    has_page_jsons: bool = False
    has_features: bool = False
    has_step_defs: bool = False
    has_page_objects: bool = False
    page_json_count: int = 0
    feature_count: int = 0
    step_def_count: int = 0
    validation_result: Optional['ValidationResult'] = None
    
    def summary(self) -> str:
        """Get a summary of the project status."""
        if not self.exists:
            return f"Project does not exist at: {self.path}"
        
        return (
            f"Project exists at: {self.path}\n"
            f"  Status: {self.status.value}\n"
            f"  Page JSONs: {self.page_json_count}\n"
            f"  Features: {self.feature_count}\n"
            f"  Step Definitions: {self.step_def_count}\n"
            f"  Page Objects: {'Yes' if self.has_page_objects else 'No'}"
        )


class ProjectScaffold:
    """
    Creates new test projects from templates.
    
    Usage:
        scaffold = ProjectScaffold()
        project_path = scaffold.create_project(
            project_name="my_project",
            base_url="https://example.com",
            environment="qa"
        )
    """
    
    # Default configuration values
    DEFAULT_CONFIG = {
        'BROWSER_TYPE': 'chromium',
        'HEADLESS': 'false',
        'SLOW_MO': '500',
        'TIMEOUT': '30000',
        'ENVIRONMENT': 'qa',
        'USER_DATA_DIR': ''  # Empty = regular context, path = persistent context
    }
    
    def __init__(self, templates_dir: Optional[str] = None):
        """
        Initialize scaffold manager.
        
        Args:
            templates_dir: Path to templates directory. If None, uses default location.
        """
        if templates_dir:
            self.templates_dir = Path(templates_dir)
        else:
            self.templates_dir = Path(__file__).parent / 'templates'
        
        if not self.templates_dir.exists():
            raise FileNotFoundError(f"Templates directory not found: {self.templates_dir}")
    
    def project_exists(self, project_name: str, output_dir: Optional[str] = None) -> bool:
        """
        Check if a project already exists.
        
        Args:
            project_name: Name of the project
            output_dir: Output directory. If None, uses default location.
            
        Returns:
            bool: True if project exists
        """
        project_dir = self._get_project_path(project_name, output_dir)
        return project_dir.exists()
    
    def get_project_info(self, project_name: str, output_dir: Optional[str] = None) -> ProjectInfo:
        """
        Get detailed information about a project.
        
        Args:
            project_name: Name of the project
            output_dir: Output directory. If None, uses default location.
            
        Returns:
            ProjectInfo with details about the project
        """
        project_dir = self._get_project_path(project_name, output_dir)
        
        if not project_dir.exists():
            return ProjectInfo(
                path=str(project_dir),
                status=ProjectStatus.NOT_EXISTS,
                exists=False
            )
        
        # Count artifacts
        page_jsons = list((project_dir / 'pagejsons_playwright').glob('*.json')) if (project_dir / 'pagejsons_playwright').exists() else []
        features = list((project_dir / 'features').glob('*.feature')) if (project_dir / 'features').exists() else []
        step_defs = list((project_dir / 'tests' / 'step_defs').glob('test_*.py')) if (project_dir / 'tests' / 'step_defs').exists() else []
        has_page_objects = (project_dir / 'pageobjects' / 'pw_pages').exists() and any((project_dir / 'pageobjects' / 'pw_pages').glob('*.py'))
        
        # Validate project
        validation_result = self.validate_project(str(project_dir))
        
        # Determine status
        if validation_result.is_valid:
            status = ProjectStatus.EXISTS_VALID
        elif len(page_jsons) > 0 or len(features) > 0 or len(step_defs) > 0:
            status = ProjectStatus.EXISTS_PARTIAL
        else:
            status = ProjectStatus.EXISTS_INVALID
        
        return ProjectInfo(
            path=str(project_dir),
            status=status,
            exists=True,
            has_page_jsons=len(page_jsons) > 0,
            has_features=len(features) > 0,
            has_step_defs=len(step_defs) > 0,
            has_page_objects=has_page_objects,
            page_json_count=len(page_jsons),
            feature_count=len(features),
            step_def_count=len(step_defs),
            validation_result=validation_result
        )
    
    def get_or_create_project(
        self,
        project_name: str,
        base_url: str,
        output_dir: Optional[str] = None,
        environment: str = 'qa',
        **options
    ) -> Tuple[str, ProjectInfo]:
        """
        Get existing project or create a new one.
        
        This is the RECOMMENDED method for agents to use. It:
        - Returns existing project info if project exists
        - Creates new project if it doesn't exist
        - Never overwrites existing projects
        
        Args:
            project_name: Name of the project
            base_url: Base URL for the application
            output_dir: Output directory. If None, uses default location.
            environment: Environment name. Default: qa
            **options: Additional configuration options
            
        Returns:
            Tuple of (project_path, ProjectInfo)
        """
        project_info = self.get_project_info(project_name, output_dir)
        
        if project_info.exists:
            logger.info(f"Project already exists: {project_info.path}")
            logger.info(f"Status: {project_info.status.value}")
            logger.info(f"Artifacts: {project_info.page_json_count} page JSONs, "
                       f"{project_info.feature_count} features, "
                       f"{project_info.step_def_count} step definitions")
            return project_info.path, project_info
        
        # Project doesn't exist, create it
        project_path, validation_result = self.create_project(
            project_name=project_name,
            base_url=base_url,
            output_dir=output_dir,
            environment=environment,
            force=False,
            **options
        )
        
        # Get updated project info
        project_info = self.get_project_info(project_name, output_dir)
        return project_path, project_info
    
    def _get_project_path(self, project_name: str, output_dir: Optional[str] = None) -> Path:
        """Get the path where a project would be located."""
        if output_dir:
            return Path(output_dir) / project_name
        else:
            src_dir = Path(__file__).parent.parent.parent.parent.parent
            return src_dir / 'projects' / project_name
    
    def create_project(
        self,
        project_name: str,
        base_url: str,
        output_dir: Optional[str] = None,
        environment: str = 'qa',
        validate: bool = True,
        force: bool = False,
        **options
    ) -> Tuple[str, Optional['ValidationResult']]:
        """
        Create a new test project from templates.
        
        WARNING: If project exists and force=False, raises an error.
        Use get_or_create_project() for safe handling of existing projects.
        
        Args:
            project_name: Name of the project (used for directory and config)
            base_url: Base URL for the application under test
            output_dir: Output directory for the project. If None, uses default location.
            environment: Environment name (qa, staging, prod). Default: qa
            validate: Run validation after creation. Default: True
            force: If True, overwrite existing project files. Default: False
            **options: Additional configuration options:
                - browser_type: Browser to use (chromium, firefox, webkit). Default: chromium
                - headless: Run headless (true/false). Default: false
                - slow_mo: Slow motion delay in ms. Default: 500
                - timeout: Default timeout in ms. Default: 30000
        
        Returns:
            Tuple of (project_path, ValidationResult or None if validation disabled)
            
        Raises:
            FileExistsError: If project exists and force=False
        """
        # Determine output directory
        project_dir = self._get_project_path(project_name, output_dir)
        
        # Check if project already exists
        if project_dir.exists():
            if not force:
                # Get info about existing project
                info = self.get_project_info(project_name, output_dir)
                raise FileExistsError(
                    f"Project already exists at: {project_dir}\n"
                    f"Status: {info.status.value}\n"
                    f"Artifacts: {info.page_json_count} page JSONs, {info.feature_count} features, "
                    f"{info.step_def_count} step definitions\n"
                    f"Use get_or_create_project() for safe handling, or force=True to overwrite."
                )
            else:
                logger.warning(f"Project exists at {project_dir}. Force=True, overwriting template files...")
                logger.warning("Note: Page JSONs, features, and step definitions will NOT be deleted.")
        
        # Build configuration variables
        config = self._build_config(project_name, base_url, environment, options)
        
        # Create directory structure
        self._create_directory_structure(project_dir)
        
        # Copy and populate templates
        self._populate_templates(project_dir, config, environment)
        
        logger.info(f"Project created successfully: {project_dir}")
        
        # Validate if requested
        validation_result = None
        if validate:
            validation_result = self.validate_project(str(project_dir))
            if validation_result.is_valid:
                logger.info(f"Validation passed: {validation_result.summary()}")
            else:
                logger.warning(f"Validation issues found: {validation_result.summary()}")
        
        return str(project_dir), validation_result
    
    def validate_project(self, project_path: str) -> 'ValidationResult':
        """
        Validate a project's artifacts.
        
        Args:
            project_path: Path to the project directory
            
        Returns:
            ValidationResult with all found issues
        """
        validator = _get_validator()
        return validator.validate_project(project_path)
    
    def validate_file(self, file_path: str) -> 'ValidationResult':
        """
        Validate a single file.
        
        Args:
            file_path: Path to the file
            
        Returns:
            ValidationResult with issues for this file
        """
        validator = _get_validator()
        return validator.validate_file(file_path)
    
    def _build_config(
        self, 
        project_name: str, 
        base_url: str, 
        environment: str, 
        options: Dict
    ) -> Dict[str, str]:
        """Build configuration dictionary with defaults and overrides."""
        config = {
            'PROJECT_NAME': project_name,
            'BASE_URL': base_url,
            'ENVIRONMENT': environment,
            **self.DEFAULT_CONFIG
        }
        
        # Apply option overrides
        option_mapping = {
            'browser_type': 'BROWSER_TYPE',
            'headless': 'HEADLESS',
            'slow_mo': 'SLOW_MO',
            'timeout': 'TIMEOUT',
            'user_data_dir': 'USER_DATA_DIR'
        }
        
        for opt_key, config_key in option_mapping.items():
            if opt_key in options:
                config[config_key] = str(options[opt_key])
        
        return config
    
    def _create_directory_structure(self, project_dir: Path) -> None:
        """Create the project directory structure."""
        directories = [
            project_dir,
            project_dir / 'configuration' / 'common',
            project_dir / 'configuration' / 'environments',
            project_dir / 'features',
            project_dir / 'pagejsons_playwright',
            project_dir / 'pageobjects' / 'pw_pages',
            project_dir / 'reports' / 'logs' / 'utility',
            project_dir / 'tests' / 'step_defs',
        ]
        
        for directory in directories:
            directory.mkdir(parents=True, exist_ok=True)
            logger.debug(f"Created directory: {directory}")
    
    def _populate_templates(
        self, 
        project_dir: Path, 
        config: Dict[str, str],
        environment: str
    ) -> None:
        """Copy templates and substitute variables."""
        
        # Template file mappings: (template_name, destination_path)
        file_mappings = [
            ('root_conftest.py.tpl', project_dir / 'conftest.py'),
            ('tests_conftest.py.tpl', project_dir / 'tests' / 'conftest.py'),
            ('pytest.ini.tpl', project_dir / 'pytest.ini'),
            ('config.ini.tpl', project_dir / 'configuration' / 'common' / 'config.ini'),
            ('logger.ini.tpl', project_dir / 'configuration' / 'common' / 'logger.ini'),
            ('environment.ini.tpl', project_dir / 'configuration' / 'environments' / f'{environment}.ini'),
        ]
        
        for template_name, dest_path in file_mappings:
            self._copy_template(template_name, dest_path, config)
        
        # Create __init__.py files
        init_locations = [
            project_dir / '__init__.py',
            project_dir / 'pageobjects' / '__init__.py',
            project_dir / 'pageobjects' / 'pw_pages' / '__init__.py',
            project_dir / 'tests' / '__init__.py',
            project_dir / 'tests' / 'step_defs' / '__init__.py',
        ]
        
        for init_path in init_locations:
            module_name = init_path.parent.name
            init_config = {**config, 'MODULE_NAME': module_name}
            self._copy_template('init.py.tpl', init_path, init_config)
    
    def _copy_template(
        self, 
        template_name: str, 
        dest_path: Path, 
        config: Dict[str, str]
    ) -> None:
        """Copy a single template file with variable substitution."""
        template_path = self.templates_dir / template_name
        
        if not template_path.exists():
            logger.warning(f"Template not found: {template_path}")
            return
        
        try:
            # Read template content
            with open(template_path, 'r', encoding='utf-8') as f:
                template_content = f.read()
            
            # Substitute variables using string.Template
            # Use safe_substitute to avoid KeyError for missing variables
            template = Template(template_content)
            populated_content = template.safe_substitute(config)
            
            # Write populated content
            with open(dest_path, 'w', encoding='utf-8') as f:
                f.write(populated_content)
            
            logger.debug(f"Created file: {dest_path}")
            
        except Exception as e:
            logger.error(f"Error copying template {template_name}: {e}")
            raise
    
    def list_templates(self) -> list:
        """List all available templates."""
        templates = []
        for template_file in self.templates_dir.glob('*.tpl'):
            templates.append(template_file.name)
        return templates
    
    def add_environment(
        self, 
        project_dir: str, 
        environment: str, 
        base_url: str,
        **options
    ) -> str:
        """
        Add a new environment configuration to an existing project.
        
        Args:
            project_dir: Path to the existing project
            environment: Environment name (e.g., 'staging', 'prod')
            base_url: Base URL for this environment
            **options: Browser and timeout options
        
        Returns:
            str: Path to the created environment file
        """
        project_path = Path(project_dir)
        env_dir = project_path / 'configuration' / 'environments'
        
        if not env_dir.exists():
            raise FileNotFoundError(f"Project configuration not found: {env_dir}")
        
        # Build config for this environment
        config = self._build_config(
            project_name=project_path.name,
            base_url=base_url,
            environment=environment,
            options=options
        )
        
        # Copy environment template
        env_file = env_dir / f'{environment}.ini'
        self._copy_template('environment.ini.tpl', env_file, config)
        
        logger.info(f"Added environment configuration: {env_file}")
        return str(env_file)


# CLI support
if __name__ == '__main__':
    import argparse
    
    parser = argparse.ArgumentParser(description='Create a new Playwright BDD test project')
    subparsers = parser.add_subparsers(dest='command', help='Commands')
    
    # Create command
    create_parser = subparsers.add_parser('create', help='Create a new project')
    create_parser.add_argument('project_name', help='Name of the project')
    create_parser.add_argument('base_url', help='Base URL of the application')
    create_parser.add_argument('--output-dir', '-o', help='Output directory (default: src/projects/)')
    create_parser.add_argument('--environment', '-e', default='qa', help='Environment name (default: qa)')
    create_parser.add_argument('--browser', '-b', default='chromium', help='Browser type (default: chromium)')
    create_parser.add_argument('--headless', action='store_true', help='Run in headless mode')
    create_parser.add_argument('--slow-mo', type=int, default=500, help='Slow motion delay in ms')
    create_parser.add_argument('--timeout', type=int, default=30000, help='Default timeout in ms')
    create_parser.add_argument('--user-data-dir', default='', help='Persistent browser profile path (for Salesforce MFA bypass)')
    create_parser.add_argument('--no-validate', action='store_true', help='Skip validation after creation')
    create_parser.add_argument('--force', '-f', action='store_true', help='Overwrite existing project files')
    
    # Info command - check if project exists
    info_parser = subparsers.add_parser('info', help='Get info about a project')
    info_parser.add_argument('project_name', help='Name of the project')
    info_parser.add_argument('--output-dir', '-o', help='Output directory (default: src/projects/)')
    
    # Validate command
    validate_parser = subparsers.add_parser('validate', help='Validate an existing project')
    validate_parser.add_argument('project_path', help='Path to the project to validate')
    validate_parser.add_argument('--verbose', '-v', action='store_true', help='Show all issues including info')
    
    # Get-or-create command (recommended for agents)
    get_or_create_parser = subparsers.add_parser('get-or-create', help='Get existing or create new project (recommended)')
    get_or_create_parser.add_argument('project_name', help='Name of the project')
    get_or_create_parser.add_argument('base_url', help='Base URL of the application')
    get_or_create_parser.add_argument('--output-dir', '-o', help='Output directory (default: src/projects/)')
    get_or_create_parser.add_argument('--environment', '-e', default='qa', help='Environment name (default: qa)')
    
    # Add-environment command (add new URL/app to existing project)
    add_env_parser = subparsers.add_parser('add-environment', help='Add new URL/environment to existing project')
    add_env_parser.add_argument('project_path', help='Path to the existing project')
    add_env_parser.add_argument('environment', help='Environment name (e.g., staging, app2, admin)')
    add_env_parser.add_argument('base_url', help='Base URL for this environment/app')
    add_env_parser.add_argument('--browser', '-b', default='chromium', help='Browser type (default: chromium)')
    add_env_parser.add_argument('--headless', action='store_true', help='Run in headless mode')
    add_env_parser.add_argument('--slow-mo', type=int, default=500, help='Slow motion delay in ms')
    add_env_parser.add_argument('--timeout', type=int, default=30000, help='Default timeout in ms')
    add_env_parser.add_argument('--user-data-dir', default='', help='Persistent browser profile path (for Salesforce MFA bypass)')
    
    args = parser.parse_args()
    
    scaffold = ProjectScaffold()
    
    if args.command == 'create':
        try:
            project_path, validation_result = scaffold.create_project(
                project_name=args.project_name,
                base_url=args.base_url,
                output_dir=args.output_dir,
                environment=args.environment,
                validate=not args.no_validate,
                force=args.force,
                browser_type=args.browser,
                headless=str(args.headless).lower(),
                slow_mo=args.slow_mo,
                timeout=args.timeout,
                user_data_dir=args.user_data_dir
            )
            
            print(f"Project created: {project_path}")
            
            if validation_result:
                print(f"\n{validation_result.summary()}")
                if not validation_result.is_valid:
                    print("\nValidation Errors:")
                    for error in validation_result.errors:
                        print(f"  - {error}")
                if validation_result.warnings:
                    print("\nWarnings:")
                    for warning in validation_result.warnings:
                        print(f"  - {warning}")
        
        except FileExistsError as e:
            print(f"ERROR: {e}")
            print("\nUse --force to overwrite, or use 'get-or-create' command instead.")
            exit(1)
    
    elif args.command == 'info':
        info = scaffold.get_project_info(args.project_name, args.output_dir)
        print(info.summary())
        
        if info.exists and info.validation_result:
            print(f"\nValidation: {info.validation_result.summary()}")
        
        # Exit code: 0 if exists and valid, 1 if not exists, 2 if exists but invalid
        if not info.exists:
            exit(1)
        elif info.status == ProjectStatus.EXISTS_VALID:
            exit(0)
        else:
            exit(2)
    
    elif args.command == 'validate':
        result = scaffold.validate_project(args.project_path)
        print(result.summary())
        
        if result.errors:
            print("\nErrors:")
            for error in result.errors:
                print(f"  - {error}")
        
        if result.warnings:
            print("\nWarnings:")
            for warning in result.warnings:
                print(f"  - {warning}")
        
        exit(0 if result.is_valid else 1)
    
    elif args.command == 'get-or-create':
        project_path, info = scaffold.get_or_create_project(
            project_name=args.project_name,
            base_url=args.base_url,
            output_dir=args.output_dir,
            environment=args.environment
        )
        
        print(info.summary())
        
        if info.validation_result:
            print(f"\nValidation: {info.validation_result.summary()}")
    
    elif args.command == 'add-environment':
        try:
            env_file = scaffold.add_environment(
                project_dir=args.project_path,
                environment=args.environment,
                base_url=args.base_url,
                browser_type=args.browser,
                headless=str(args.headless).lower(),
                slow_mo=args.slow_mo,
                timeout=args.timeout,
                user_data_dir=args.user_data_dir
            )
            print(f"Environment added successfully: {env_file}")
            print(f"\nTo use this environment in tests:")
            print(f"  - Set environment in pytest: pytest --env={args.environment}")
            print(f"  - Or access URL: prop.environment.get('urls', 'test.baseURI1.homepage')")
            if args.user_data_dir:
                print(f"  - Using persistent browser profile: {args.user_data_dir}")
        except FileNotFoundError as e:
            print(f"ERROR: {e}")
            exit(1)
    
    else:
        parser.print_help()
