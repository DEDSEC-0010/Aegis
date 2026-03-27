'use client';

import type { Task } from '@/lib/api';

interface TaskListProps {
    tasks: Task[];
    onSelectTask: (taskId: string) => void;
    selectedTaskId?: string;
}

function formatTime(isoString: string): string {
    const date = new Date(isoString);
    return date.toLocaleTimeString('en-US', {
        hour: '2-digit',
        minute: '2-digit',
        hour12: false
    });
}

function formatDate(isoString: string): string {
    const date = new Date(isoString);
    const today = new Date();

    if (date.toDateString() === today.toDateString()) {
        return 'Today';
    }

    const yesterday = new Date(today);
    yesterday.setDate(yesterday.getDate() - 1);
    if (date.toDateString() === yesterday.toDateString()) {
        return 'Yesterday';
    }

    return date.toLocaleDateString('en-US', { month: 'short', day: 'numeric' });
}

export default function TaskList({ tasks, onSelectTask, selectedTaskId }: TaskListProps) {
    if (tasks.length === 0) {
        return (
            <div className="empty-state">
                <span className="empty-state-text">No research tasks yet</span>
                <p className="empty-state-text" style={{ marginTop: '8px', opacity: 0.7 }}>
                    Enter a research objective above to begin.
                </p>
            </div>
        );
    }

    return (
        <div className="task-list" role="listbox" aria-label="Research Tasks">
            {tasks.map((task) => (
                <div
                    key={task.task_id}
                    className={`task-item ${selectedTaskId === task.task_id ? 'selected' : ''}`}
                    onClick={() => onSelectTask(task.task_id)}
                    role="option"
                    tabIndex={0}
                    aria-selected={selectedTaskId === task.task_id}
                    onKeyDown={(e) => {
                        if (e.key === 'Enter' || e.key === ' ') {
                            e.preventDefault();
                            onSelectTask(task.task_id);
                        }
                    }}
                >
                    <div className="task-header">
                        <div className={`task-status-dot ${task.status}`} />
                        <span className="task-meta">
                            {formatDate(task.created_at)} · {formatTime(task.created_at)}
                        </span>
                    </div>
                    <p className="task-objective">{task.objective}</p>
                    {task.status === 'running' && (
                        <span className="task-meta" style={{ marginTop: '8px' }}>
                            Iteration {task.iteration_count}
                        </span>
                    )}
                </div>
            ))}
        </div>
    );
}
