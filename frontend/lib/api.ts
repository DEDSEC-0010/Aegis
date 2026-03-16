// API Client for Aegis FastAPI Backend

const API_BASE = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000';

export interface Task {
    task_id: string;
    status: 'queued' | 'running' | 'completed' | 'failed';
    objective: string;
    created_at: string;
    iteration_count: number;
    current_node?: string;
    critic_verdict?: string;
    critic_feedback?: string[];
    final_report?: string;
    error?: string;
}

export interface TaskListItem {
    task_id: string;
    status: string;
    objective: string;
    created_at: string;
}

export interface Report {
    task_id: string;
    objective: string;
    report: string;
    generated_at: string;
}

// Start a new research task
export async function startResearch(objective: string): Promise<Task> {
    const response = await fetch(`${API_BASE}/research`, {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify({ objective }),
    });

    if (!response.ok) {
        throw new Error(`Failed to start research: ${response.statusText}`);
    }

    return response.json();
}

// Get task status
export async function getTaskStatus(taskId: string): Promise<Task> {
    const response = await fetch(`${API_BASE}/status/${taskId}`);

    if (!response.ok) {
        throw new Error(`Failed to get task status: ${response.statusText}`);
    }

    return response.json();
}

// Get final report
export async function getReport(taskId: string): Promise<Report> {
    const response = await fetch(`${API_BASE}/report/${taskId}`);

    if (!response.ok) {
        throw new Error(`Failed to get report: ${response.statusText}`);
    }

    return response.json();
}

// List all tasks
export async function listTasks(): Promise<{ tasks: TaskListItem[] }> {
    const response = await fetch(`${API_BASE}/tasks`);

    if (!response.ok) {
        throw new Error(`Failed to list tasks: ${response.statusText}`);
    }

    return response.json();
}

// Delete a task
export async function deleteTask(taskId: string): Promise<void> {
    const response = await fetch(`${API_BASE}/tasks/${taskId}`, {
        method: 'DELETE',
    });

    if (!response.ok) {
        throw new Error(`Failed to delete task: ${response.statusText}`);
    }
}

// Health check
export async function healthCheck(): Promise<{ name: string; status: string; version: string }> {
    const response = await fetch(`${API_BASE}/`);

    if (!response.ok) {
        throw new Error(`API not available: ${response.statusText}`);
    }

    return response.json();
}
