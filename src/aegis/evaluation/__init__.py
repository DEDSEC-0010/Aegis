"""
Aegis Evaluation Module

This module provides evaluation capabilities for the Aegis multi-agent system:
- LangSmith integration for tracing
- Ragas metrics for RAG evaluation
- Custom Gemini-as-judge evaluator
"""

from aegis.evaluation.evaluators import (
    GeminiJudgeEvaluator,
    evaluate_agent_output,
    run_quick_eval,
)
from aegis.evaluation.datasets import (
    EvalDataset,
    EvalCase,
    load_dataset,
    save_dataset,
)
from aegis.evaluation.metrics import (
    EvalMetrics,
    aggregate_metrics,
)

__all__ = [
    # Evaluators
    "GeminiJudgeEvaluator",
    "evaluate_agent_output",
    "run_quick_eval",
    # Datasets
    "EvalDataset",
    "EvalCase",
    "load_dataset",
    "save_dataset",
    # Metrics
    "EvalMetrics",
    "aggregate_metrics",
]
