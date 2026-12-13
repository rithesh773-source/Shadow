"""Skill source resolvers — Hermes, OpenClaw, generic GitHub."""

from shadow.skills.sources.base import ResolvedSkill, SourceResolver
from shadow.skills.sources.github import GitHubResolver
from shadow.skills.sources.hermes import HERMES_REPO_URL, HermesResolver
from shadow.skills.sources.openclaw import OPENCLAW_REPO_URL, OpenClawResolver

__all__ = [
    "GitHubResolver",
    "HERMES_REPO_URL",
    "HermesResolver",
    "OPENCLAW_REPO_URL",
    "OpenClawResolver",
    "ResolvedSkill",
    "SourceResolver",
]
