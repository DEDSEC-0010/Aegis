'use client';

import { useState, useEffect, useCallback } from 'react';
import Sidebar from '@/components/Sidebar';
import ResearchInput from '@/components/ResearchInput';
import AgentPipeline from '@/components/AgentPipeline';
import TaskList from '@/components/TaskList';
import ReportViewer from '@/components/ReportViewer';
import { startResearch, getTaskStatus, listTasks, type Task } from '@/lib/api';

// Map node names to agent IDs
function nodeToAgent(nodeName: string): string {
  const mapping: Record<string, string> = {
    'researcher': 'researcher',
    'analyst': 'analyst',
    'critic': 'critic',
    'strategist': 'strategist',
  };
  return mapping[nodeName?.toLowerCase()] || '';
}

export default function Home() {
  const [tasks, setTasks] = useState<Task[]>([]);
  const [selectedTaskId, setSelectedTaskId] = useState<string | null>(null);
  const [selectedTask, setSelectedTask] = useState<Task | null>(null);
  const [isLoading, setIsLoading] = useState(false);
  const [showReport, setShowReport] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const fetchTasks = useCallback(async () => {
    try {
      const response = await listTasks();
      // Fetch full details for each task
      const fullTasks = await Promise.all(
        response.tasks.map(t => getTaskStatus(t.task_id))
      );
      setTasks(fullTasks.sort((a, b) =>
        new Date(b.created_at).getTime() - new Date(a.created_at).getTime()
      ));
    } catch (err) {
      console.error('Failed to fetch tasks:', err);
    }
  }, []);

  // Fetch all tasks on mount
  useEffect(() => {
    // We fetch inside an async IIFE to avoid the synchronous setState eslint warning.
    (async () => {
      await fetchTasks();
    })();
  }, [fetchTasks]);

  // Poll for task updates when there are running tasks
  useEffect(() => {
    const runningTasks = tasks.filter(t => t.status === 'running' || t.status === 'queued');
    if (runningTasks.length === 0) return;

    const interval = setInterval(() => {
      runningTasks.forEach(async (task) => {
        try {
          const updated = await getTaskStatus(task.task_id);
          setTasks(prev => prev.map(t =>
            t.task_id === updated.task_id ? updated : t
          ));

          // Update selected task if it's the one being polled
          if (selectedTaskId === updated.task_id) {
            setSelectedTask(updated);
          }
        } catch (err) {
          console.error('Failed to poll task:', err);
        }
      });
    }, 2000);

    return () => clearInterval(interval);
  }, [tasks, selectedTaskId]);

  const handleSubmit = async (objective: string) => {
    setIsLoading(true);
    setError(null);

    try {
      const task = await startResearch(objective);
      const fullTask = await getTaskStatus(task.task_id);
      setTasks(prev => [fullTask, ...prev]);
      setSelectedTaskId(task.task_id);
      setSelectedTask(fullTask);
      setShowReport(false);
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to start research');
    } finally {
      setIsLoading(false);
    }
  };

  const handleSelectTask = useCallback(async (taskId: string) => {
    setSelectedTaskId(taskId);
    try {
      const task = await getTaskStatus(taskId);
      setSelectedTask(task);
      if (task.status === 'completed' && task.final_report) {
        setShowReport(true);
      } else {
        setShowReport(false);
      }
    } catch (err) {
      console.error('Failed to fetch task:', err);
    }
  }, []);

  // Get current agent from selected task
  const currentAgent = selectedTask ? nodeToAgent(selectedTask.current_node || '') : undefined;

  return (
    <div className="app-layout">
      <Sidebar currentPage="research" />

      <main className="main-content">
        {/* Research Input */}
        <ResearchInput onSubmit={handleSubmit} isLoading={isLoading} />

        {error && (
          <div className="section" style={{ color: '#ff6b6b', fontSize: '0.75rem' }}>
            {error}
          </div>
        )}

        {/* Agent Pipeline - Show when task is selected */}
        {selectedTask && (
          <AgentPipeline
            currentAgent={currentAgent}
            status={selectedTask.status}
          />
        )}

        {/* Report View or Task List */}
        {showReport && selectedTask?.final_report ? (
          <ReportViewer
            objective={selectedTask.objective}
            report={selectedTask.final_report}
            taskId={selectedTask.task_id}
            onBack={() => setShowReport(false)}
          />
        ) : (
          <TaskList
            tasks={tasks}
            onSelectTask={handleSelectTask}
            selectedTaskId={selectedTaskId || undefined}
          />
        )}
      </main>
    </div>
  );
}
