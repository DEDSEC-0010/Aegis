"""
LangGraph Orchestration - State machine for the Aegis agent coalition.

This module defines the graph topology that governs agent interactions:
Start -> Researcher -> Analyst -> Critic -> (Conditional) -> Strategist/Loop -> End
"""

import time
from typing import Literal
from langgraph.graph import StateGraph, END
from langgraph.checkpoint.sqlite import SqliteSaver
from aegis.state import AegisState
from aegis.agents.researcher import researcher_agent
from aegis.agents.analyst import analyst_agent
from aegis.agents.critic import critic_agent
from aegis.agents.strategist import strategist_agent

# Delay between agent calls (seconds) - helps with API rate limits
AGENT_DELAY_SECONDS = 5  # Minimal delay for paid tier


def with_delay(agent_fn, delay_seconds: int = AGENT_DELAY_SECONDS):
    """Wrap an agent function to add a delay before execution."""
    def wrapper(state: AegisState) -> dict:
        print(f"   ⏳ Waiting {delay_seconds}s for rate limit...")
        time.sleep(delay_seconds)
        return agent_fn(state)
    return wrapper


def route_after_critic(state: AegisState) -> Literal["researcher", "analyst", "strategist"]:
    """
    Conditional routing based on the Critic's verdict.
    
    The Critic determines whether:
    - The analysis is approved and ready for the Strategist
    - More research data is needed (route back to Researcher)
    - Calculations need fixing (route back to Analyst)
    
    After 3 iterations, we force approval to prevent infinite loops.
    """
    verdict = state.get("critic_verdict", "approved")
    iteration = state.get("iteration_count", 0)
    
    # Prevent infinite loops
    if iteration >= 3:
        return "strategist"
    
    if verdict == "approved":
        return "strategist"
    elif verdict == "data_missing":
        return "researcher"
    elif verdict == "math_error":
        return "analyst"
    else:
        # Default to approved for unknown verdicts
        return "strategist"


def create_aegis_graph(checkpoint_path: str | None = None, use_delays: bool = True):
    """
    Create the Aegis agent graph with optional checkpointing.
    
    Args:
        checkpoint_path: Path to SQLite database for checkpointing.
                        If None, no checkpointing is used.
        use_delays: If True, add delays between agent calls for rate limiting.
    
    Returns:
        Compiled LangGraph ready for execution
    """
    # Initialize the graph with our state schema
    graph = StateGraph(AegisState)
    
    # Wrap agents with delays if needed (for API rate limiting)
    if use_delays:
        researcher = with_delay(researcher_agent)
        analyst = with_delay(analyst_agent)
        critic = with_delay(critic_agent)
        strategist = with_delay(strategist_agent)
    else:
        researcher = researcher_agent
        analyst = analyst_agent
        critic = critic_agent
        strategist = strategist_agent
    
    # Add all agent nodes
    graph.add_node("researcher", researcher)
    graph.add_node("analyst", analyst)
    graph.add_node("critic", critic)
    graph.add_node("strategist", strategist)
    
    # Define the edges (workflow)
    # Start with the Researcher
    graph.set_entry_point("researcher")
    
    # Researcher -> Analyst (always)
    graph.add_edge("researcher", "analyst")
    
    # Analyst -> Critic (always)
    graph.add_edge("analyst", "critic")
    
    # Critic -> Conditional routing
    graph.add_conditional_edges(
        "critic",
        route_after_critic,
        {
            "researcher": "researcher",  # Loop back for more data
            "analyst": "analyst",         # Loop back for recalculation
            "strategist": "strategist",   # Approved - proceed to synthesis
        }
    )
    
    # Strategist -> End
    graph.add_edge("strategist", END)
    
    # Compile with optional checkpointing
    if checkpoint_path:
        checkpointer = SqliteSaver.from_conn_string(checkpoint_path)
        return graph.compile(checkpointer=checkpointer)
    
    return graph.compile()


def create_initial_state(objective: str) -> AegisState:
    """
    Create the initial state for a new research task.
    
    Args:
        objective: The research objective/query from the user
    
    Returns:
        Initialized AegisState ready for graph execution
    """
    return AegisState(
        messages=[],
        research_objective=objective,
        raw_documents=[],
        financial_data={},
        code_artifacts=[],
        critic_feedback=[],
        iteration_count=0,
        critic_verdict="",
        final_report=None,
    )


# Create a default graph instance for simple usage
def get_default_graph():
    """Get the default Aegis graph without checkpointing."""
    return create_aegis_graph()
