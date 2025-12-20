'use client';

type AgentStatus = 'pending' | 'active' | 'completed';

interface AgentPipelineProps {
    currentAgent?: string;
    status?: 'queued' | 'running' | 'completed' | 'failed';
}

const agents = [
    { id: 'researcher', name: 'Researcher', number: '01' },
    { id: 'analyst', name: 'Analyst', number: '02' },
    { id: 'critic', name: 'Critic', number: '03' },
    { id: 'strategist', name: 'Strategist', number: '04' },
];

function getAgentStatus(agentId: string, currentAgent?: string, taskStatus?: string): AgentStatus {
    if (!currentAgent || taskStatus === 'queued') return 'pending';

    const currentIndex = agents.findIndex(a => a.id === currentAgent);
    const agentIndex = agents.findIndex(a => a.id === agentId);

    if (taskStatus === 'completed') return 'completed';
    if (agentIndex < currentIndex) return 'completed';
    if (agentIndex === currentIndex) return 'active';
    return 'pending';
}

export default function AgentPipeline({ currentAgent, status }: AgentPipelineProps) {
    return (
        <div className="pipeline-container">
            {agents.map((agent) => {
                const agentStatus = getAgentStatus(agent.id, currentAgent, status);

                return (
                    <div key={agent.id} className="pipeline-stage">
                        <span className="stage-number">{agent.number}</span>
                        <span className="stage-name">{agent.name}</span>
                        <div
                            className={`stage-indicator ${agentStatus}`}
                            title={agentStatus}
                        />
                    </div>
                );
            })}
        </div>
    );
}
