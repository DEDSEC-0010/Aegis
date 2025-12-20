"""
Evaluation Datasets Module

Dataset management for evaluation:
- Load/save evaluation datasets in JSON format
- Create datasets from agent run outputs
"""

from dataclasses import dataclass, field, asdict
from typing import List, Dict, Any, Optional
import json
from pathlib import Path
from datetime import datetime


@dataclass
class EvalCase:
    """A single evaluation case (input + expected output + actual output)."""
    
    # Input
    case_id: str
    research_objective: str
    
    # Expected (ground truth) - optional for automated evaluation
    expected_sources: List[str] = field(default_factory=list)
    expected_key_points: List[str] = field(default_factory=list)
    expected_answer: str = ""
    
    # Actual output from agent run
    actual_output: str = ""
    actual_sources: List[str] = field(default_factory=list)
    agent_states: Dict[str, Any] = field(default_factory=dict)
    
    # Metadata
    created_at: str = field(default_factory=lambda: datetime.now().isoformat())
    tags: List[str] = field(default_factory=list)
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return asdict(self)
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "EvalCase":
        """Create from dictionary."""
        return cls(
            case_id=data.get("case_id", ""),
            research_objective=data.get("research_objective", ""),
            expected_sources=data.get("expected_sources", []),
            expected_key_points=data.get("expected_key_points", []),
            expected_answer=data.get("expected_answer", ""),
            actual_output=data.get("actual_output", ""),
            actual_sources=data.get("actual_sources", []),
            agent_states=data.get("agent_states", {}),
            created_at=data.get("created_at", datetime.now().isoformat()),
            tags=data.get("tags", []),
        )


@dataclass
class EvalDataset:
    """Collection of evaluation cases."""
    
    name: str
    description: str = ""
    cases: List[EvalCase] = field(default_factory=list)
    created_at: str = field(default_factory=lambda: datetime.now().isoformat())
    version: str = "1.0"
    
    def add_case(self, case: EvalCase) -> None:
        """Add an evaluation case to the dataset."""
        self.cases.append(case)
    
    def get_case(self, case_id: str) -> Optional[EvalCase]:
        """Get a case by ID."""
        for case in self.cases:
            if case.case_id == case_id:
                return case
        return None
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "name": self.name,
            "description": self.description,
            "cases": [c.to_dict() for c in self.cases],
            "created_at": self.created_at,
            "version": self.version,
        }
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "EvalDataset":
        """Create from dictionary."""
        return cls(
            name=data.get("name", ""),
            description=data.get("description", ""),
            cases=[EvalCase.from_dict(c) for c in data.get("cases", [])],
            created_at=data.get("created_at", datetime.now().isoformat()),
            version=data.get("version", "1.0"),
        )


def load_dataset(path: str) -> EvalDataset:
    """
    Load an evaluation dataset from a JSON file.
    
    Args:
        path: Path to the JSON file
        
    Returns:
        EvalDataset instance
    """
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)
    return EvalDataset.from_dict(data)


def save_dataset(dataset: EvalDataset, path: str) -> None:
    """
    Save an evaluation dataset to a JSON file.
    
    Args:
        dataset: EvalDataset to save
        path: Path to save the JSON file
    """
    path_obj = Path(path)
    path_obj.parent.mkdir(parents=True, exist_ok=True)
    
    with open(path, "w", encoding="utf-8") as f:
        json.dump(dataset.to_dict(), f, indent=2)


def create_dataset_from_run(
    research_objective: str,
    final_report: str,
    sources: List[str],
    agent_states: Dict[str, Any],
    case_id: Optional[str] = None,
    tags: Optional[List[str]] = None,
) -> EvalCase:
    """
    Create an evaluation case from an Aegis run.
    
    Args:
        research_objective: The original research query
        final_report: The final report from Strategist
        sources: List of sources found by Researcher
        agent_states: Dictionary of agent states
        case_id: Optional case ID (auto-generated if not provided)
        tags: Optional list of tags
        
    Returns:
        EvalCase ready for evaluation
    """
    if case_id is None:
        case_id = f"run_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
    
    return EvalCase(
        case_id=case_id,
        research_objective=research_objective,
        actual_output=final_report,
        actual_sources=sources,
        agent_states=agent_states,
        tags=tags or [],
    )


# Sample golden dataset for testing
SAMPLE_GOLDEN_DATASET = EvalDataset(
    name="aegis_golden_v1",
    description="Sample golden dataset for Aegis evaluation testing",
    cases=[
        EvalCase(
            case_id="finance_001",
            research_objective="Analyze Apple (AAPL) stock performance and provide investment recommendation",
            expected_key_points=[
                "Current stock price and recent trend",
                "Revenue and earnings growth",
                "Market position and competition",
                "Risk factors",
                "Buy/Hold/Sell recommendation with reasoning",
            ],
            tags=["finance", "stock_analysis"],
        ),
        EvalCase(
            case_id="market_002",
            research_objective="What are the key trends in the AI chip market for 2024?",
            expected_key_points=[
                "Major players (NVIDIA, AMD, Intel, custom silicon)",
                "Market size and growth projections",
                "Key technological developments",
                "Supply chain considerations",
            ],
            tags=["market_research", "technology"],
        ),
        EvalCase(
            case_id="company_003",
            research_objective="Compare Tesla and BYD electric vehicle strategies",
            expected_key_points=[
                "Market share comparison",
                "Technology and battery approach",
                "Geographic focus",
                "Financial performance",
                "Future outlook",
            ],
            tags=["company_analysis", "automotive"],
        ),
    ],
)


if __name__ == "__main__":
    # Create sample dataset file
    import os
    
    data_dir = os.path.join(os.path.dirname(__file__), "..", "..", "..", "data", "eval")
    os.makedirs(data_dir, exist_ok=True)
    
    sample_path = os.path.join(data_dir, "golden_dataset.json")
    save_dataset(SAMPLE_GOLDEN_DATASET, sample_path)
    print(f"Created sample dataset at: {sample_path}")
