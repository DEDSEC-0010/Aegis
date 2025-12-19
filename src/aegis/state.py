"""Aegis State Schema - Central data structure for agent communication."""

from typing import Annotated, Any, TypedDict
from langchain_core.messages import BaseMessage
from langgraph.graph.message import add_messages


class Document(TypedDict):
    """A retrieved document with metadata."""
    content: str
    source: str
    metadata: dict[str, Any]


class CodeArtifact(TypedDict):
    """Result of code execution."""
    code: str
    output: str
    success: bool


class AegisState(TypedDict):
    """
    Central state schema passed between all agents in the Aegis system.
    
    This state accumulates information as it flows through:
    Researcher -> Analyst -> Critic -> Strategist
    
    The Critic may route back to Researcher or Analyst if quality gates fail.
    """
    
    # Conversation history - uses add_messages reducer for proper merging
    messages: Annotated[list[BaseMessage], add_messages]
    
    # The user's research objective/query
    research_objective: str
    
    # Raw documents gathered by the Researcher
    raw_documents: list[Document]
    
    # Structured financial data extracted by the Analyst
    financial_data: dict[str, Any]
    
    # Code execution results from the Analyst
    code_artifacts: list[CodeArtifact]
    
    # Feedback from the Critic agent
    critic_feedback: list[str]
    
    # Current iteration count (for loop detection)
    iteration_count: int
    
    # Critic's verdict: "approved", "data_missing", "math_error"
    critic_verdict: str
    
    # Final strategic report from the Strategist
    final_report: str | None
