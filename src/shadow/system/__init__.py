"""Top-level system composition: ShadowSystem, SystemBuilder, and helpers."""

from shadow.system.builder import SystemBuilder
from shadow.system.bundles import (
    AgentRuntime,
    Observability,
    Scheduling,
    SecurityContext,
)
from shadow.system.core import ShadowSystem
from shadow.system.orchestrator import QueryOrchestrator
from shadow.system.protocols import OrchestratorDeps

__all__ = [
    "AgentRuntime",
    "ShadowSystem",
    "Observability",
    "OrchestratorDeps",
    "QueryOrchestrator",
    "Scheduling",
    "SecurityContext",
    "SystemBuilder",
]
