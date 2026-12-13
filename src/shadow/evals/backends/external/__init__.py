"""External-framework subprocess backends (Hermes Agent, OpenClaw)."""

from shadow.evals.backends.external.hermes_agent import HermesBackend
from shadow.evals.backends.external.openclaw import OpenClawBackend

__all__ = ["HermesBackend", "OpenClawBackend"]
