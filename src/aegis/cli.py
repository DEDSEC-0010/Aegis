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


def run_evaluation(dataset_path: str = None):
    """Run evaluation on a dataset or quick demo."""
    from aegis.evaluation import run_quick_eval
    from aegis.evaluation.evaluators import get_langsmith_status
    
    print("=" * 60)
    print("🎯 AEGIS EVALUATION PIPELINE")
    print("=" * 60)
    
    # Show LangSmith status
    status = get_langsmith_status()
    print(f"\n📊 LangSmith Tracing: {'✅ Enabled' if status['tracing_enabled'] else '❌ Disabled'}")
    if not status['tracing_enabled']:
        print("   To enable: Set LANGCHAIN_TRACING_V2=true and LANGCHAIN_API_KEY in .env")
    
    if dataset_path:
        from aegis.evaluation.datasets import load_dataset
        from aegis.evaluation.evaluators import GeminiJudgeEvaluator
        from aegis.evaluation.metrics import generate_report
        
        print(f"\n📁 Loading dataset: {dataset_path}")
        dataset = load_dataset(dataset_path)
        print(f"   Found {len(dataset.cases)} cases")
        
        judge = GeminiJudgeEvaluator()
        metrics_list = []
        
        for case in dataset.cases:
            if case.actual_output:
                print(f"\n   Evaluating: {case.case_id}...")
                metrics = judge.evaluate_case(case)
                metrics_list.append(metrics)
                print(f"   ✅ Score: {metrics.gemini_overall:.2f}")
            else:
                print(f"   ⏭️  Skipping {case.case_id} (no output)")
        
        if metrics_list:
            print("\n" + generate_report(metrics_list))
    else:
        print("\n🔬 Running quick evaluation demo...")
        run_quick_eval()


def main():
    """Main CLI entry point."""
    if len(sys.argv) < 2:
        print("Usage:")
        print("  python -m aegis.cli <research objective>")
        print("  python -m aegis.cli eval [dataset_path]")
        print("\nExamples:")
        print('  python -m aegis.cli "Analyze NVIDIA stock performance"')
        print('  python -m aegis.cli eval')
        print('  python -m aegis.cli eval ./data/eval/my_dataset.json')
        sys.exit(1)
    
    # Handle eval subcommand
    if sys.argv[1] == "eval":
        dataset_path = sys.argv[2] if len(sys.argv) > 2 else None
        run_evaluation(dataset_path)
        return
    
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

