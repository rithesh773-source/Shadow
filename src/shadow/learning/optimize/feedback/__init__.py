"""Feedback subsystem: LLM-as-judge scoring and signal aggregation."""

from shadow.learning.optimize.feedback.collector import FeedbackCollector
from shadow.learning.optimize.feedback.judge import TraceJudge

__all__ = ["TraceJudge", "FeedbackCollector"]
