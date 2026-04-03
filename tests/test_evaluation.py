"""
Tests for Aegis Evaluation Module.
"""

import pytest
import json
from pathlib import Path

from aegis.evaluation.datasets import (
    EvalCase,
    EvalDataset,
    load_dataset,
    save_dataset,
    create_dataset_from_run,
)
from aegis.evaluation.metrics import (
    EvalMetrics,
    aggregate_metrics,
    generate_report,
)


class TestEvalCase:
    """Tests for EvalCase dataclass."""
    
    def test_create_eval_case(self):
        """Test creating an evaluation case."""
        case = EvalCase(
            case_id="test_001",
            research_objective="Test objective",
        )
        assert case.case_id == "test_001"
        assert case.research_objective == "Test objective"
        assert case.expected_sources == []
    
    def test_eval_case_to_dict(self):
        """Test converting case to dictionary."""
        case = EvalCase(
            case_id="test_001",
            research_objective="Test objective",
            tags=["test"],
        )
        data = case.to_dict()
        assert data["case_id"] == "test_001"
        assert data["tags"] == ["test"]
    
    def test_eval_case_from_dict(self):
        """Test creating case from dictionary."""
        data = {
            "case_id": "test_002",
            "research_objective": "From dict objective",
            "expected_key_points": ["point1", "point2"],
        }
        case = EvalCase.from_dict(data)
        assert case.case_id == "test_002"
        assert len(case.expected_key_points) == 2


class TestEvalDataset:
    """Tests for EvalDataset class."""
    
    def test_create_dataset(self):
        """Test creating a dataset."""
        dataset = EvalDataset(
            name="test_dataset",
            description="Test description",
        )
        assert dataset.name == "test_dataset"
        assert len(dataset.cases) == 0
    
    def test_add_case(self):
        """Test adding a case to dataset."""
        dataset = EvalDataset(name="test")
        case = EvalCase(case_id="c1", research_objective="obj1")
        dataset.add_case(case)
        assert len(dataset.cases) == 1
    
    def test_get_case(self):
        """Test retrieving a case by ID."""
        dataset = EvalDataset(name="test")
        case = EvalCase(case_id="c1", research_objective="obj1")
        dataset.add_case(case)
        
        found = dataset.get_case("c1")
        assert found is not None
        assert found.case_id == "c1"
        
        not_found = dataset.get_case("nonexistent")
        assert not_found is None


class TestDatasetIO:
    """Tests for dataset save/load operations."""
    
    def test_save_and_load_dataset(self, tmp_path):
        """Test saving and loading a dataset."""
        dataset = EvalDataset(
            name="io_test",
            description="Testing save/load",
        )
        dataset.add_case(EvalCase(case_id="c1", research_objective="obj1"))
        
        path = str(tmp_path / "test_dataset.json")
        save_dataset(dataset, path)
        
        loaded = load_dataset(path)
        assert loaded.name == "io_test"
        assert len(loaded.cases) == 1
        assert loaded.cases[0].case_id == "c1"


class TestEvalMetrics:
    """Tests for EvalMetrics dataclass."""
    
    def test_create_metrics(self):
        """Test creating metrics."""
        metrics = EvalMetrics(
            relevancy_score=0.85,
            faithfulness_score=0.90,
            case_id="test_001",
        )
        assert metrics.relevancy_score == 0.85
        assert metrics.case_id == "test_001"
    
    def test_metrics_to_dict(self):
        """Test converting metrics to dictionary."""
        metrics = EvalMetrics(relevancy_score=0.75)
        data = metrics.to_dict()
        assert data["relevancy_score"] == 0.75
    
    def test_metrics_from_dict(self):
        """Test creating metrics from dictionary."""
        data = {
            "relevancy_score": 0.80,
            "gemini_overall": 0.85,
        }
        metrics = EvalMetrics.from_dict(data)
        assert metrics.relevancy_score == 0.80
        assert metrics.gemini_overall == 0.85


class TestAggregateMetrics:
    """Tests for metrics aggregation."""
    
    def test_aggregate_empty_list(self):
        """Test aggregating empty list."""
        result = aggregate_metrics([])
        assert result["count"] == 0
        assert "error" in result
    
    def test_aggregate_metrics(self):
        """Test aggregating multiple metrics."""
        metrics_list = [
            EvalMetrics(relevancy_score=0.80, faithfulness_score=0.85),
            EvalMetrics(relevancy_score=0.90, faithfulness_score=0.95),
        ]
        
        import math
        result = aggregate_metrics(metrics_list)
        assert result["count"] == 2
        assert math.isclose(result["relevancy_score"]["mean"], 0.85)
        assert result["relevancy_score"]["min"] == 0.80
        assert result["relevancy_score"]["max"] == 0.90
        assert math.isclose(result["faithfulness_score"]["mean"], 0.90)
    
    def test_generate_report(self):
        """Test generating markdown report."""
        metrics_list = [
            EvalMetrics(relevancy_score=0.80, gemini_overall=0.85, case_id="t1"),
        ]
        
        report = generate_report(metrics_list)
        assert "# Aegis Evaluation Report" in report
        assert "Relevancy" in report


class TestCreateDatasetFromRun:
    """Tests for creating datasets from agent runs."""
    
    def test_create_from_run(self):
        """Test creating a case from run output."""
        case = create_dataset_from_run(
            research_objective="Test objective",
            final_report="Test report content",
            sources=["source1.com", "source2.com"],
            agent_states={"key": "value"},
            case_id="run_001",
            tags=["automated"],
        )
        
        assert case.research_objective == "Test objective"
        assert case.actual_output == "Test report content"
        assert len(case.actual_sources) == 2
        assert case.case_id == "run_001"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
