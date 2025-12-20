"""
Evaluation Metrics Module

Aggregation and reporting of evaluation results.
"""

from dataclasses import dataclass, field
from typing import List, Dict, Any, Optional
import json
from datetime import datetime


@dataclass
class EvalMetrics:
    """Container for evaluation metrics from a single evaluation run."""
    
    # Core metrics
    relevancy_score: float = 0.0
    faithfulness_score: float = 0.0
    completeness_score: float = 0.0
    accuracy_score: float = 0.0
    
    # Agent-specific metrics
    researcher_recall: float = 0.0  # Did researcher find enough sources?
    analyst_precision: float = 0.0  # Are calculations correct?
    critic_effectiveness: float = 0.0  # Did critic catch issues?
    strategist_synthesis: float = 0.0  # Quality of final report
    
    # Gemini judge scores
    gemini_overall: float = 0.0
    gemini_reasoning: str = ""
    
    # Metadata
    eval_timestamp: str = field(default_factory=lambda: datetime.now().isoformat())
    case_id: str = ""
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert metrics to dictionary."""
        return {
            "relevancy_score": self.relevancy_score,
            "faithfulness_score": self.faithfulness_score,
            "completeness_score": self.completeness_score,
            "accuracy_score": self.accuracy_score,
            "researcher_recall": self.researcher_recall,
            "analyst_precision": self.analyst_precision,
            "critic_effectiveness": self.critic_effectiveness,
            "strategist_synthesis": self.strategist_synthesis,
            "gemini_overall": self.gemini_overall,
            "gemini_reasoning": self.gemini_reasoning,
            "eval_timestamp": self.eval_timestamp,
            "case_id": self.case_id,
        }
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "EvalMetrics":
        """Create metrics from dictionary."""
        return cls(
            relevancy_score=data.get("relevancy_score", 0.0),
            faithfulness_score=data.get("faithfulness_score", 0.0),
            completeness_score=data.get("completeness_score", 0.0),
            accuracy_score=data.get("accuracy_score", 0.0),
            researcher_recall=data.get("researcher_recall", 0.0),
            analyst_precision=data.get("analyst_precision", 0.0),
            critic_effectiveness=data.get("critic_effectiveness", 0.0),
            strategist_synthesis=data.get("strategist_synthesis", 0.0),
            gemini_overall=data.get("gemini_overall", 0.0),
            gemini_reasoning=data.get("gemini_reasoning", ""),
            eval_timestamp=data.get("eval_timestamp", datetime.now().isoformat()),
            case_id=data.get("case_id", ""),
        )


def aggregate_metrics(metrics_list: List[EvalMetrics]) -> Dict[str, Any]:
    """
    Aggregate multiple evaluation metrics into summary statistics.
    
    Args:
        metrics_list: List of EvalMetrics from multiple evaluation runs
        
    Returns:
        Dictionary with aggregated statistics (mean, min, max, count)
    """
    if not metrics_list:
        return {"error": "No metrics to aggregate", "count": 0}
    
    # Fields to aggregate
    numeric_fields = [
        "relevancy_score",
        "faithfulness_score", 
        "completeness_score",
        "accuracy_score",
        "researcher_recall",
        "analyst_precision",
        "critic_effectiveness",
        "strategist_synthesis",
        "gemini_overall",
    ]
    
    aggregated = {
        "count": len(metrics_list),
        "aggregated_at": datetime.now().isoformat(),
    }
    
    for field_name in numeric_fields:
        values = [getattr(m, field_name) for m in metrics_list]
        aggregated[field_name] = {
            "mean": sum(values) / len(values),
            "min": min(values),
            "max": max(values),
        }
    
    return aggregated


def generate_report(
    metrics_list: List[EvalMetrics],
    output_format: str = "markdown"
) -> str:
    """
    Generate a human-readable evaluation report.
    
    Args:
        metrics_list: List of evaluation metrics
        output_format: "markdown" or "json"
        
    Returns:
        Formatted report string
    """
    if output_format == "json":
        return json.dumps(aggregate_metrics(metrics_list), indent=2)
    
    # Markdown format
    agg = aggregate_metrics(metrics_list)
    
    report = f"""# Aegis Evaluation Report

**Generated**: {agg.get('aggregated_at', 'N/A')}
**Samples Evaluated**: {agg.get('count', 0)}

## Overall Scores

| Metric | Mean | Min | Max |
|--------|------|-----|-----|
| Relevancy | {agg.get('relevancy_score', {}).get('mean', 0):.2f} | {agg.get('relevancy_score', {}).get('min', 0):.2f} | {agg.get('relevancy_score', {}).get('max', 0):.2f} |
| Faithfulness | {agg.get('faithfulness_score', {}).get('mean', 0):.2f} | {agg.get('faithfulness_score', {}).get('min', 0):.2f} | {agg.get('faithfulness_score', {}).get('max', 0):.2f} |
| Completeness | {agg.get('completeness_score', {}).get('mean', 0):.2f} | {agg.get('completeness_score', {}).get('min', 0):.2f} | {agg.get('completeness_score', {}).get('max', 0):.2f} |
| Accuracy | {agg.get('accuracy_score', {}).get('mean', 0):.2f} | {agg.get('accuracy_score', {}).get('min', 0):.2f} | {agg.get('accuracy_score', {}).get('max', 0):.2f} |

## Agent Performance

| Agent | Score (Mean) |
|-------|--------------|
| Researcher (Recall) | {agg.get('researcher_recall', {}).get('mean', 0):.2f} |
| Analyst (Precision) | {agg.get('analyst_precision', {}).get('mean', 0):.2f} |
| Critic (Effectiveness) | {agg.get('critic_effectiveness', {}).get('mean', 0):.2f} |
| Strategist (Synthesis) | {agg.get('strategist_synthesis', {}).get('mean', 0):.2f} |

## Gemini Judge Overall

**Mean Score**: {agg.get('gemini_overall', {}).get('mean', 0):.2f}
"""
    
    return report


if __name__ == "__main__":
    # Quick test
    test_metrics = [
        EvalMetrics(
            relevancy_score=0.85,
            faithfulness_score=0.90,
            completeness_score=0.75,
            gemini_overall=0.82,
            case_id="test_1"
        ),
        EvalMetrics(
            relevancy_score=0.88,
            faithfulness_score=0.85,
            completeness_score=0.80,
            gemini_overall=0.85,
            case_id="test_2"
        ),
    ]
    
    print(generate_report(test_metrics))
