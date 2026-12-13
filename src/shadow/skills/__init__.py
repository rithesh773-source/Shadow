"""Skill system — reusable multi-tool compositions."""

from shadow.skills.dependency import (
    DependencyCycleError,
    DepthExceededError,
    build_dependency_graph,
    compute_capability_union,
    validate_dependencies,
)
from shadow.skills.executor import SkillExecutor, SkillResult
from shadow.skills.importer import ImportResult, SkillImporter
from shadow.skills.loader import (
    discover_skills,
    load_skill,
    load_skill_directory,
    load_skill_markdown,
)
from shadow.skills.manager import SkillManager
from shadow.skills.parser import SkillParseError, SkillParser
from shadow.skills.tool_adapter import SkillTool
from shadow.skills.tool_translator import TOOL_TRANSLATION, ToolTranslator
from shadow.skills.types import SkillManifest, SkillStep

__all__ = [
    "DependencyCycleError",
    "DepthExceededError",
    "ImportResult",
    "SkillExecutor",
    "SkillImporter",
    "SkillManager",
    "SkillManifest",
    "SkillParseError",
    "SkillParser",
    "SkillResult",
    "SkillStep",
    "SkillTool",
    "TOOL_TRANSLATION",
    "ToolTranslator",
    "build_dependency_graph",
    "compute_capability_union",
    "discover_skills",
    "load_skill",
    "load_skill_directory",
    "load_skill_markdown",
    "validate_dependencies",
]
