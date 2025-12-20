"""
FastAPI Server - REST API for the Aegis Intelligence System.

Provides endpoints for:
- Starting new research tasks
- Checking task status
- Human-in-the-loop approval
"""

import os
import uuid
from datetime import datetime
from typing import Optional
from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException, BackgroundTasks
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from dotenv import load_dotenv

from aegis.graph import create_aegis_graph, create_initial_state

# Load environment variables
load_dotenv()

# Store for active tasks (in production, use Redis or database)
tasks_store: dict = {}


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application lifespan handler."""
    # Startup
    print("[AEGIS] Intelligence System starting...")
    print(f"   Using Gemini model: {os.getenv('GEMINI_MODEL', 'gemini-1.5-flash')}")
    yield
    # Shutdown
    print("[AEGIS] Shutting down...")


app = FastAPI(
    title="Aegis Intelligence System",
    description="Autonomous Strategic Market Intelligence API",
    version="0.1.0",
    lifespan=lifespan,
)

# CORS middleware for frontend access
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure appropriately for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Request/Response Models
class ResearchRequest(BaseModel):
    """Request to start a new research task."""
    objective: str
    
    class Config:
        json_schema_extra = {
            "example": {
                "objective": "Analyze NVIDIA's competitive position in the AI chip market"
            }
        }


class TaskResponse(BaseModel):
    """Response containing task information."""
    task_id: str
    status: str
    objective: str
    created_at: str
    iteration_count: int
    final_report: Optional[str] = None


class TaskStatusResponse(BaseModel):
    """Detailed task status response."""
    task_id: str
    status: str
    objective: str
    created_at: str
    iteration_count: int
    critic_verdict: Optional[str] = None
    critic_feedback: list[str] = []
    final_report: Optional[str] = None


# Background task runner
def run_research_task(task_id: str, objective: str):
    """Run the research task in the background."""
    try:
        tasks_store[task_id]["status"] = "running"
        
        # Create initial state
        initial_state = create_initial_state(objective)
        
        # Run the graph with proper checkpointer context
        checkpoint_path = os.getenv("CHECKPOINT_DB_PATH", "./data/checkpoints.db")
        
        # Use SqliteSaver as context manager
        from langgraph.checkpoint.sqlite import SqliteSaver
        with SqliteSaver.from_conn_string(checkpoint_path) as checkpointer:
            # Create the graph with the checkpointer
            graph = create_aegis_graph(checkpointer=checkpointer)
            
            # Run the graph
            config = {"configurable": {"thread_id": task_id}}
            final_state = None
            
            for state in graph.stream(initial_state, config):
                # Update task store with progress
                if state:
                    node_name = list(state.keys())[0]
                    node_state = state[node_name]
                    tasks_store[task_id]["current_node"] = node_name
                    if "iteration_count" in node_state:
                        tasks_store[task_id]["iteration_count"] = node_state["iteration_count"]
                    if "critic_verdict" in node_state:
                        tasks_store[task_id]["critic_verdict"] = node_state["critic_verdict"]
                    if "critic_feedback" in node_state:
                        tasks_store[task_id]["critic_feedback"] = node_state["critic_feedback"]
                    if "final_report" in node_state:
                        tasks_store[task_id]["final_report"] = node_state["final_report"]
                        
                    final_state = node_state
        
        tasks_store[task_id]["status"] = "completed"
        
    except Exception as e:
        tasks_store[task_id]["status"] = "failed"
        tasks_store[task_id]["error"] = str(e)
        print(f"Task {task_id} failed: {e}")


@app.get("/")
async def root():
    """Health check endpoint."""
    return {
        "name": "Aegis Intelligence System",
        "status": "operational",
        "version": "0.1.0",
    }


@app.post("/research", response_model=TaskResponse)
async def start_research(request: ResearchRequest, background_tasks: BackgroundTasks):
    """
    Start a new research task.
    
    The task runs asynchronously. Use /status/{task_id} to check progress.
    """
    task_id = str(uuid.uuid4())
    created_at = datetime.now().isoformat()
    
    # Initialize task in store
    tasks_store[task_id] = {
        "status": "queued",
        "objective": request.objective,
        "created_at": created_at,
        "iteration_count": 0,
        "current_node": None,
        "critic_verdict": None,
        "critic_feedback": [],
        "final_report": None,
        "error": None,
    }
    
    # Start background task
    background_tasks.add_task(run_research_task, task_id, request.objective)
    
    return TaskResponse(
        task_id=task_id,
        status="queued",
        objective=request.objective,
        created_at=created_at,
        iteration_count=0,
    )


@app.get("/status/{task_id}", response_model=TaskStatusResponse)
async def get_task_status(task_id: str):
    """Get the status of a research task."""
    if task_id not in tasks_store:
        raise HTTPException(status_code=404, detail="Task not found")
    
    task = tasks_store[task_id]
    
    return TaskStatusResponse(
        task_id=task_id,
        status=task["status"],
        objective=task["objective"],
        created_at=task["created_at"],
        iteration_count=task["iteration_count"],
        critic_verdict=task.get("critic_verdict"),
        critic_feedback=task.get("critic_feedback", []),
        final_report=task.get("final_report"),
    )


@app.get("/report/{task_id}")
async def get_report(task_id: str):
    """Get the final report for a completed task."""
    if task_id not in tasks_store:
        raise HTTPException(status_code=404, detail="Task not found")
    
    task = tasks_store[task_id]
    
    if task["status"] != "completed":
        raise HTTPException(
            status_code=400, 
            detail=f"Task not completed. Current status: {task['status']}"
        )
    
    if not task.get("final_report"):
        raise HTTPException(status_code=404, detail="No report generated")
    
    return {
        "task_id": task_id,
        "objective": task["objective"],
        "report": task["final_report"],
        "generated_at": datetime.now().isoformat(),
    }


@app.get("/tasks")
async def list_tasks():
    """List all tasks."""
    return {
        "tasks": [
            {
                "task_id": task_id,
                "status": task["status"],
                "objective": task["objective"][:100] + "..." if len(task["objective"]) > 100 else task["objective"],
                "created_at": task["created_at"],
            }
            for task_id, task in tasks_store.items()
        ]
    }


@app.delete("/tasks/{task_id}")
async def delete_task(task_id: str):
    """Delete a task from the store."""
    if task_id not in tasks_store:
        raise HTTPException(status_code=404, detail="Task not found")
    
    del tasks_store[task_id]
    return {"message": f"Task {task_id} deleted"}


# For direct running
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "aegis.server:app",
        host=os.getenv("HOST", "0.0.0.0"),
        port=int(os.getenv("PORT", 8000)),
        reload=True,
    )
