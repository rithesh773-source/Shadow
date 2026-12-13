"""Agents primitive — multi-turn reasoning and tool use."""

from __future__ import annotations

import logging

from shadow.agents._stubs import (
    AgentContext,
    AgentResult,
    BaseAgent,
    ToolUsingAgent,
)

logger = logging.getLogger(__name__)

# Import agent modules to trigger @AgentRegistry.register() decorators
try:
    import shadow.agents.simple  # noqa: F401
except ImportError:
    pass

try:
    import shadow.agents.orchestrator  # noqa: F401
except ImportError:
    pass

try:
    import shadow.agents.native_react  # noqa: F401
except ImportError:
    pass

try:
    import shadow.agents.native_openhands  # noqa: F401
except ImportError:
    pass

try:
    import shadow.agents.react  # noqa: F401 -- backward-compat shim
except ImportError:
    pass

try:
    import shadow.agents.openhands  # noqa: F401
except ImportError:
    pass

try:
    import shadow.agents.rlm  # noqa: F401
except ImportError:
    pass

try:
    import shadow.agents.claude_code  # noqa: F401
except ImportError:
    pass

try:
    import shadow.agents.opencode  # noqa: F401
except ImportError:
    pass

try:
    import shadow.agents.operative  # noqa: F401
except ImportError:
    pass

try:
    import shadow.agents.monitor  # noqa: F401
except ImportError:
    pass

try:
    import shadow.agents.monitor_operative  # noqa: F401
except ImportError:
    pass

try:
    import shadow.agents.deep_research  # noqa: F401
except ImportError:
    pass

try:
    import shadow.agents.morning_digest  # noqa: F401
except ImportError:
    pass

# Hybrid local+cloud paradigm agents (Minions, Conductor, Archon, Advisors,
# SkillOrchestra, ToolOrchestra). Each module registers under its own name
# via @AgentRegistry.register(). Optional deps may make some unavailable.
try:
    import shadow.agents.hybrid  # noqa: F401
except ImportError:
    pass

# Registry alias: "react" -> NativeReActAgent (for backward compat)
try:
    from shadow.core.registry import AgentRegistry

    if AgentRegistry.contains("native_react") and not AgentRegistry.contains("react"):
        AgentRegistry.register_value("react", AgentRegistry.get("native_react"))
except Exception as exc:
    logger.debug("Registry alias 'react' creation skipped: %s", exc)

__all__ = ["AgentContext", "AgentResult", "BaseAgent", "ToolUsingAgent"]
