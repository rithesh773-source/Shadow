"""Operators — persistent, scheduled autonomous agents."""

from shadow.operators.loader import load_operator
from shadow.operators.manager import OperatorManager
from shadow.operators.types import OperatorManifest

__all__ = ["OperatorManifest", "OperatorManager", "load_operator"]
