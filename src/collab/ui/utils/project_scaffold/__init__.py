"""
Project Scaffold Module

Provides utilities to create new Playwright BDD test projects from templates.
Includes validation for generated artifacts and existing project detection.
"""

from collab.ui.utils.project_scaffold.scaffold_manager import (
    ProjectScaffold,
    ProjectStatus,
    ProjectInfo
)
from collab.ui.utils.project_scaffold.artifact_validator import (
    ArtifactValidator,
    ValidationResult,
    ValidationIssue,
    ValidationSeverity,
    validate_project,
    validate_file
)

__all__ = [
    'ProjectScaffold',
    'ProjectStatus',
    'ProjectInfo',
    'ArtifactValidator',
    'ValidationResult',
    'ValidationIssue',
    'ValidationSeverity',
    'validate_project',
    'validate_file'
]
