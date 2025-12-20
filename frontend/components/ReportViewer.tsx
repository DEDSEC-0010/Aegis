'use client';

import { useEffect, useState } from 'react';
import ReactMarkdown from 'react-markdown';

interface ReportViewerProps {
    objective: string;
    report: string;
    taskId: string;
    onBack: () => void;
}

export default function ReportViewer({ objective, report, taskId, onBack }: ReportViewerProps) {
    const [copied, setCopied] = useState(false);

    const handleCopy = async () => {
        try {
            await navigator.clipboard.writeText(report);
            setCopied(true);
            setTimeout(() => setCopied(false), 2000);
        } catch (err) {
            console.error('Failed to copy:', err);
        }
    };

    return (
        <div className="report-container">
            <div className="report-header">
                <div className="flex justify-between items-center" style={{ marginBottom: '16px' }}>
                    <button
                        onClick={onBack}
                        className="submit-button"
                        style={{ margin: 0 }}
                    >
                        ← Back
                    </button>
                    <button
                        onClick={handleCopy}
                        className="submit-button"
                        style={{ margin: 0 }}
                    >
                        {copied ? 'Copied!' : 'Copy'}
                    </button>
                </div>
                <span className="report-title">Research Report</span>
                <h1 className="report-objective">{objective}</h1>
            </div>

            <div className="report-content">
                <ReactMarkdown>{report}</ReactMarkdown>
            </div>
        </div>
    );
}
