"""
Tests for Aegis tools.
"""

import pytest
from aegis.tools.search import search_web, search_news
from aegis.tools.finance import get_market_data, get_stock_info
from aegis.tools.code_exec import execute_python


class TestSearchTools:
    """Tests for search tools."""
    
    def test_search_web_returns_results(self):
        """Test that web search returns formatted results."""
        result = search_web.invoke({"query": "Python programming", "max_results": 3})
        assert isinstance(result, str)
        assert len(result) > 0
        # Should contain numbered results
        assert "[1]" in result or "No results" in result
    
    def test_search_news_returns_results(self):
        """Test that news search returns formatted results."""
        result = search_news.invoke({"query": "technology news", "max_results": 3})
        assert isinstance(result, str)
        assert len(result) > 0


class TestFinanceTools:
    """Tests for finance tools."""
    
    def test_get_stock_info(self):
        """Test fetching stock info."""
        result = get_stock_info.invoke({"ticker": "AAPL"})
        assert isinstance(result, str)
        assert "AAPL" in result.upper() or "Apple" in result
    
    def test_get_market_data(self):
        """Test fetching market data."""
        result = get_market_data.invoke({"ticker": "AAPL", "period": "1mo"})
        assert isinstance(result, str)
        # Should be CSV format
        assert "Date" in result or "error" in result.lower()


class TestCodeExecution:
    """Tests for code execution tool."""
    
    def test_simple_calculation(self):
        """Test basic Python execution."""
        code = "print(2 + 2)"
        result = execute_python.invoke({"code": code})
        assert "4" in result
    
    def test_pandas_available(self):
        """Test that pandas is available."""
        code = """
import pandas as pd
df = pd.DataFrame({'a': [1, 2, 3]})
print(df['a'].sum())
"""
        result = execute_python.invoke({"code": code})
        assert "6" in result
    
    def test_numpy_available(self):
        """Test that numpy is available."""
        code = """
import numpy as np
arr = np.array([1, 2, 3, 4, 5])
print(f"Mean: {arr.mean()}")
"""
        result = execute_python.invoke({"code": code})
        assert "Mean:" in result
        assert "3.0" in result
    
    def test_timeout_handling(self):
        """Test that infinite loops are handled."""
        code = "while True: pass"
        result = execute_python.invoke({"code": code, "timeout": 2})
        assert "TIMEOUT" in result


class TestStateSchema:
    """Tests for state schema."""
    
    def test_aegis_state_creation(self):
        """Test creating AegisState."""
        from aegis.state import AegisState, Document
        
        state = AegisState(
            messages=[],
            research_objective="Test objective",
            raw_documents=[],
            financial_data={},
            code_artifacts=[],
            critic_feedback=[],
            iteration_count=0,
            critic_verdict="",
            final_report=None,
        )
        
        assert state["research_objective"] == "Test objective"
        assert state["iteration_count"] == 0


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
