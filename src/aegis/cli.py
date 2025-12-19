"""
Aegis CLI - Command line interface for running research tasks.
"""

import os
import sys
from dotenv import load_dotenv

# Load environment variables
load_dotenv()


def run_research(objective: str):
    """Run a research task synchronously and print the report."""
    from aegis.graph import create_aegis_graph, create_initial_state
    
    print("=" * 60)
    print("🛡️  AEGIS INTELLIGENCE SYSTEM")
    print("=" * 60)
    print(f"\n📋 Research Objective:\n{objective}\n")
    print("-" * 60)
    
    # Create the graph
    graph = create_aegis_graph()
    
    # Create initial state
    initial_state = create_initial_state(objective)
    
    # Run the graph with streaming
    print("\n🔄 Starting research pipeline...\n")
    
    final_state = None
    for state in graph.stream(initial_state):
        if state:
            node_name = list(state.keys())[0]
            node_state = state[node_name]
            
            if node_name == "researcher":
                print("📚 Researcher: Gathering information...")
            elif node_name == "analyst":
                print("📊 Analyst: Performing quantitative analysis...")
            elif node_name == "critic":
                verdict = node_state.get("critic_verdict", "unknown")
                print(f"🔍 Critic: Review complete - Verdict: {verdict.upper()}")
                if verdict != "approved":
                    iteration = node_state.get("iteration_count", 0)
                    print(f"   ↩️  Iteration {iteration} - Looping back...")
            elif node_name == "strategist":
                print("🎯 Strategist: Synthesizing strategic report...")
            
            final_state = node_state
    
    print("\n" + "=" * 60)
    print("📄 FINAL REPORT")
    print("=" * 60)
    
    if final_state and final_state.get("final_report"):
        print(final_state["final_report"])
    else:
        print("❌ No report generated")
    
    print("\n" + "=" * 60)
    print("✅ Research complete")
    print("=" * 60)


def main():
    """Main CLI entry point."""
    if len(sys.argv) < 2:
        print("Usage: python -m aegis.cli <research objective>")
        print("\nExample:")
        print('  python -m aegis.cli "Analyze NVIDIA stock performance"')
        sys.exit(1)
    
    # Check for API key
    if not os.getenv("GOOGLE_API_KEY"):
        print("❌ Error: GOOGLE_API_KEY environment variable not set")
        print("\nTo fix:")
        print("1. Copy .env.example to .env")
        print("2. Add your Gemini API key to .env")
        print("3. Get a free key at: https://aistudio.google.com/apikey")
        sys.exit(1)
    
    objective = " ".join(sys.argv[1:])
    run_research(objective)


if __name__ == "__main__":
    main()
