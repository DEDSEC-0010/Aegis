"""
Aegis Evaluators Module

Three evaluation approaches:
1. Ragas - Open-source RAG metrics (faithfulness, relevancy)
2. GeminiJudge - Custom LLM-as-judge using Gemini
3. LangSmith - Tracing integration (via environment variables)

All evaluators are designed to work with the free tier of their respective services.
"""

import os
import json
from typing import Dict, Any, List, Optional
from dataclasses import dataclass
from dotenv import load_dotenv

load_dotenv()

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import SystemMessage, HumanMessage

from aegis.evaluation.metrics import EvalMetrics
from aegis.evaluation.datasets import EvalCase


# =============================================================================
# Gemini-as-Judge Evaluator
# =============================================================================

GEMINI_JUDGE_PROMPT = """You are an expert evaluator for a financial research AI system called Aegis.

Your task is to evaluate the quality of an AI-generated research report based on the given research objective.

## Evaluation Criteria

Score each criterion from 0.0 to 1.0:

1. **Relevancy** (0-1): Does the output directly address the research objective?
2. **Completeness** (0-1): Are all important aspects covered?
3. **Accuracy** (0-1): Are the claims factually correct and well-supported?
4. **Faithfulness** (0-1): Are conclusions grounded in the cited sources?
5. **Actionability** (0-1): Does the report provide actionable insights?

## Output Format

Return ONLY valid JSON in this exact format:
```json
{
    "relevancy_score": 0.0,
    "completeness_score": 0.0,
    "accuracy_score": 0.0,
    "faithfulness_score": 0.0,
    "actionability_score": 0.0,
    "overall_score": 0.0,
    "reasoning": "Brief explanation of scores",
    "strengths": ["strength1", "strength2"],
    "improvements": ["improvement1", "improvement2"]
}
```

Be fair but rigorous. A score of 0.8+ should indicate excellent quality."""


class GeminiJudgeEvaluator:
    """
    LLM-as-judge evaluator using Gemini.
    
    Uses your existing Gemini API quota (free tier compatible).
    """
    
    def __init__(self, model_name: Optional[str] = None):
        """
        Initialize the Gemini judge.
        
        Args:
            model_name: Gemini model to use. Defaults to GEMINI_MODEL_CRITIC
                       (typically gemini-3-flash for best reasoning)
        """
        self.model_name = model_name or os.getenv("GEMINI_MODEL_CRITIC", "gemini-2.0-flash")
        self.model = ChatGoogleGenerativeAI(
            model=self.model_name,
            temperature=0.1,  # Low temp for consistent evaluation
        )
    
    def evaluate(
        self,
        research_objective: str,
        agent_output: str,
        sources: Optional[List[str]] = None,
    ) -> Dict[str, Any]:
        """
        Evaluate an agent output using Gemini as judge.
        
        Args:
            research_objective: The original research query
            agent_output: The final output to evaluate
            sources: Optional list of sources cited
            
        Returns:
            Dictionary with evaluation scores and reasoning
        """
        sources_text = ""
        if sources:
            sources_text = f"\n\n## Sources Cited\n" + "\n".join(f"- {s}" for s in sources)
        
        eval_prompt = f"""## Research Objective
{research_objective}

## Agent Output to Evaluate
{agent_output}
{sources_text}

Evaluate this output according to the criteria. Return only valid JSON."""

        messages = [
            SystemMessage(content=GEMINI_JUDGE_PROMPT),
            HumanMessage(content=eval_prompt),
        ]
        
        try:
            response = self.model.invoke(messages)
            
            # Parse JSON from response
            content = response.content
            
            # Try to extract JSON from markdown code blocks if present
            if "```json" in content:
                content = content.split("```json")[1].split("```")[0]
            elif "```" in content:
                content = content.split("```")[1].split("```")[0]
            
            result = json.loads(content.strip())
            return result
            
        except json.JSONDecodeError as e:
            return {
                "error": f"Failed to parse judge response: {e}",
                "raw_response": response.content if 'response' in dir() else "No response",
                "overall_score": 0.0,
            }
        except Exception as e:
            return {
                "error": str(e),
                "overall_score": 0.0,
            }
    
    def evaluate_case(self, case: EvalCase) -> EvalMetrics:
        """
        Evaluate an EvalCase and return EvalMetrics.
        
        Args:
            case: EvalCase with research objective and actual output
            
        Returns:
            EvalMetrics with scores populated
        """
        result = self.evaluate(
            research_objective=case.research_objective,
            agent_output=case.actual_output,
            sources=case.actual_sources,
        )
        
        return EvalMetrics(
            relevancy_score=result.get("relevancy_score", 0.0),
            faithfulness_score=result.get("faithfulness_score", 0.0),
            completeness_score=result.get("completeness_score", 0.0),
            accuracy_score=result.get("accuracy_score", 0.0),
            gemini_overall=result.get("overall_score", 0.0),
            gemini_reasoning=result.get("reasoning", ""),
            case_id=case.case_id,
        )


# =============================================================================
# Ragas Evaluator (Open Source)
# =============================================================================

class RagasEvaluator:
    """
    RAG evaluation using Ragas library.
    
    This evaluator is 100% open source and free.
    Metrics: faithfulness, answer relevancy, context precision/recall
    
    Note: Requires `pip install ragas` (in optional eval dependencies)
    """
    
    def __init__(self):
        """Initialize Ragas evaluator."""
        self._ragas_available = False
        try:
            from ragas.metrics import faithfulness, answer_relevancy
            self._ragas_available = True
        except ImportError:
            pass
    
    @property
    def is_available(self) -> bool:
        """Check if ragas is installed."""
        return self._ragas_available
    
    def evaluate(
        self,
        question: str,
        answer: str,
        contexts: List[str],
    ) -> Dict[str, float]:
        """
        Evaluate using Ragas metrics.
        
        Args:
            question: The research question
            answer: The generated answer
            contexts: List of context strings used to generate answer
            
        Returns:
            Dictionary with Ragas metric scores
        """
        if not self._ragas_available:
            return {
                "error": "Ragas not installed. Run: pip install ragas",
                "faithfulness": 0.0,
                "answer_relevancy": 0.0,
            }
        
        try:
            from ragas import evaluate as ragas_evaluate
            from ragas.metrics import faithfulness, answer_relevancy
            from datasets import Dataset
            
            # Prepare dataset in Ragas format
            data = {
                "question": [question],
                "answer": [answer],
                "contexts": [contexts],
            }
            dataset = Dataset.from_dict(data)
            
            # Run evaluation
            result = ragas_evaluate(
                dataset,
                metrics=[faithfulness, answer_relevancy],
            )
            
            return {
                "faithfulness": result["faithfulness"],
                "answer_relevancy": result["answer_relevancy"],
            }
            
        except Exception as e:
            return {
                "error": str(e),
                "faithfulness": 0.0,
                "answer_relevancy": 0.0,
            }


# =============================================================================
# LangSmith Integration
# =============================================================================

def setup_langsmith_tracing() -> bool:
    """
    Enable LangSmith tracing if configured.
    
    Checks for LANGCHAIN_API_KEY and LANGCHAIN_TRACING_V2 in environment.
    
    Returns:
        True if LangSmith is configured, False otherwise
    """
    api_key = os.getenv("LANGCHAIN_API_KEY")
    tracing = os.getenv("LANGCHAIN_TRACING_V2", "").lower() == "true"
    
    if api_key and tracing:
        # LangSmith is automatically enabled when these env vars are set
        # The LangChain SDK handles the rest
        return True
    
    return False


def get_langsmith_status() -> Dict[str, Any]:
    """
    Get current LangSmith configuration status.
    
    Returns:
        Dictionary with configuration status
    """
    return {
        "tracing_enabled": os.getenv("LANGCHAIN_TRACING_V2", "").lower() == "true",
        "api_key_set": bool(os.getenv("LANGCHAIN_API_KEY")),
        "project": os.getenv("LANGCHAIN_PROJECT", "default"),
        "endpoint": os.getenv("LANGCHAIN_ENDPOINT", "https://api.smith.langchain.com"),
    }


# =============================================================================
# Convenience Functions
# =============================================================================

def evaluate_agent_output(
    research_objective: str,
    agent_output: str,
    sources: Optional[List[str]] = None,
    use_ragas: bool = False,
    contexts: Optional[List[str]] = None,
) -> Dict[str, Any]:
    """
    Convenience function to evaluate agent output.
    
    Args:
        research_objective: The original research query
        agent_output: The final output to evaluate
        sources: Optional list of cited sources
        use_ragas: Whether to include Ragas metrics (requires installation)
        contexts: Context strings for Ragas evaluation
        
    Returns:
        Dictionary with all evaluation results
    """
    results = {}
    
    # Gemini judge evaluation
    gemini_judge = GeminiJudgeEvaluator()
    results["gemini_judge"] = gemini_judge.evaluate(
        research_objective=research_objective,
        agent_output=agent_output,
        sources=sources,
    )
    
    # Ragas evaluation (if requested and available)
    if use_ragas and contexts:
        ragas_eval = RagasEvaluator()
        if ragas_eval.is_available:
            results["ragas"] = ragas_eval.evaluate(
                question=research_objective,
                answer=agent_output,
                contexts=contexts,
            )
        else:
            results["ragas"] = {"error": "Ragas not installed"}
    
    # LangSmith status
    results["langsmith"] = get_langsmith_status()
    
    return results


def run_quick_eval() -> None:
    """
    Run a quick evaluation demo to verify the module works.
    
    This uses a simple mock example - no API calls required for testing.
    """
    print("=" * 60)
    print("Aegis Evaluation Module - Quick Test")
    print("=" * 60)
    
    # Test data
    test_objective = "What is Apple's current stock performance?"
    test_output = """
    ## Apple (AAPL) Stock Analysis
    
    **Current Price**: $175.50 (as of analysis date)
    **52-Week Range**: $142.00 - $199.62
    
    ### Key Findings
    - Apple continues to show strong financial performance
    - iPhone sales remain the primary revenue driver
    - Services segment showing consistent growth
    
    ### Recommendation
    HOLD - The stock is fairly valued at current levels.
    """
    
    print("\n📊 Testing Gemini Judge Evaluator...")
    print("-" * 40)
    
    judge = GeminiJudgeEvaluator()
    result = judge.evaluate(
        research_objective=test_objective,
        agent_output=test_output,
    )
    
    if "error" in result:
        print(f"⚠️  Error: {result['error']}")
    else:
        print(f"✅ Overall Score: {result.get('overall_score', 'N/A')}")
        print(f"   Relevancy: {result.get('relevancy_score', 'N/A')}")
        print(f"   Completeness: {result.get('completeness_score', 'N/A')}")
        print(f"   Reasoning: {result.get('reasoning', 'N/A')[:100]}...")
    
    print("\n🔗 LangSmith Status:")
    print("-" * 40)
    status = get_langsmith_status()
    for key, value in status.items():
        print(f"   {key}: {value}")
    
    print("\n" + "=" * 60)
    print("Quick test complete!")


if __name__ == "__main__":
    run_quick_eval()
