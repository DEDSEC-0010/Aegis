"""
LangGraph Orchestration - State machine for the Aegis agent coalition.

This module defines the graph topology that governs agent interactions:
Start -> Researcher -> Analyst -> Critic -> (Conditional) -> Strategist/Loop -> End
"""

import time
from typing import Literal
from langgraph.graph import StateGraph, END
from aegis.state import AegisState
from aegis.agents.researcher import researcher_agent
from aegis.agents.analyst import analyst_agent
from aegis.agents.critic import critic_agent
from aegis.agents.strategist import strategist_agent

# Per-agent delay configuration (seconds) based on model RPM limits
# gemini-2.5-flash-lite: 10 RPM -> 6s base + 1s buffer = 7s
# gemini-2.5-flash: 5 RPM -> 12s base + 3s buffer = 15s
# gemini-3-flash: 5 RPM -> 12s base + 3s buffer = 15s
AGENT_DELAYS = {
    "researcher": 7,    # gemini-2.5-flash-lite (10 RPM)
    "analyst": 15,      # gemini-2.5-flash (5 RPM)
    "critic": 15,       # gemini-3-flash (5 RPM)
    "strategist": 15,   # gemini-2.5-flash (5 RPM)
}


def with_delay(agent_fn, agent_name: str):
    """Wrap an agent function to add model-specific delay before execution."""
    delay_seconds = AGENT_DELAYS.get(agent_name, 15)
    def wrapper(state: AegisState) -> dict:
        print(f"   [DELAY] Waiting {delay_seconds}s for {agent_name} ({agent_fn.__name__}) rate limit...")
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


def create_aegis_graph(checkpointer=None, use_delays: bool = True):
    """
    Create the Aegis agent graph with optional checkpointing.
    
    Args:
        checkpointer: An optional checkpointer instance (e.g., SqliteSaver).
                     If None, no checkpointing is used.
        use_delays: If True, add delays between agent calls for rate limiting.
    
    Returns:
        Compiled LangGraph ready for execution
    """
    # Initialize the graph with our state schema
    graph = StateGraph(AegisState)
    
    # Wrap agents with delays if needed (for API rate limiting)
    if use_delays:
        researcher = with_delay(researcher_agent, "researcher")
        analyst = with_delay(analyst_agent, "analyst")
        critic = with_delay(critic_agent, "critic")
        strategist = with_delay(strategist_agent, "strategist")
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
    
    # Compile with optional checkpointer
    if checkpointer:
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
