'use client';

import { useState } from 'react';

interface ResearchInputProps {
    onSubmit: (objective: string) => void;
    isLoading?: boolean;
}

export default function ResearchInput({ onSubmit, isLoading = false }: ResearchInputProps) {
    const [objective, setObjective] = useState('');

    const handleSubmit = (e: React.FormEvent) => {
        e.preventDefault();
        if (objective.trim() && !isLoading) {
            onSubmit(objective.trim());
            setObjective('');
        }
    };

    const handleKeyDown = (e: React.KeyboardEvent) => {
        if (e.key === 'Enter' && !e.shiftKey) {
            e.preventDefault();
            handleSubmit(e);
        }
    };

    return (
        <div className="research-input-container">
            <form onSubmit={handleSubmit}>
                <input
                    type="text"
                    className="research-input"
                    placeholder="Enter research objective"
                    aria-label="Research objective"
                    value={objective}
                    onChange={(e) => setObjective(e.target.value)}
                    onKeyDown={handleKeyDown}
                    disabled={isLoading}
                />
                <button
                    type="submit"
                    className="submit-button"
                    disabled={!objective.trim() || isLoading}
                    title={isLoading ? 'Research in progress...' : !objective.trim() ? 'Enter an objective to start' : 'Initiate Research'}
                >
                    {isLoading ? 'Processing...' : 'Initiate Research'}
                </button>
            </form>
        </div>
    );
}
