'use client';

import { useRef, useState } from 'react';
import ReactMarkdown from 'react-markdown';

interface ReportViewerProps {
    objective: string;
    report: string;
    taskId: string;
    onBack: () => void;
}

export default function ReportViewer({ objective, report, taskId, onBack }: ReportViewerProps) {
    const [copied, setCopied] = useState(false);
    const [downloading, setDownloading] = useState(false);
    const reportRef = useRef<HTMLDivElement>(null);

    const handleCopy = async () => {
        try {
            await navigator.clipboard.writeText(report);
            setCopied(true);
            setTimeout(() => setCopied(false), 2000);
        } catch (err) {
            console.error('Failed to copy:', err);
        }
    };

    const handleDownloadPDF = async () => {
        if (!reportRef.current) return;

        setDownloading(true);
        try {
            // Dynamic import for client-side only
            const html2pdf = (await import('html2pdf.js')).default;

            const element = reportRef.current;
            const filename = `aegis-report-${taskId.slice(0, 8)}.pdf`;

            const opt = {
                margin: [10, 10, 10, 10],
                filename: filename,
                image: { type: 'jpeg', quality: 0.98 },
                html2canvas: {
                    scale: 2,
                    useCORS: true,
                    letterRendering: true,
                },
                jsPDF: {
                    unit: 'mm',
                    format: 'a4',
                    orientation: 'portrait' as const
                },
                pagebreak: { mode: 'avoid-all' }
            };

            await html2pdf().set(opt).from(element).save();
        } catch (err) {
            console.error('Failed to generate PDF:', err);
            alert('Failed to generate PDF. Please try again.');
        } finally {
            setDownloading(false);
        }
    };

    return (
        <div className="report-container">
            <div className="report-header">
                <div className="flex justify-between items-center" style={{ marginBottom: '16px', gap: '8px' }}>
                    <button
                        onClick={onBack}
                        className="submit-button"
                        style={{ margin: 0 }}
                    >
                        ← Back
                    </button>
                    <div style={{ display: 'flex', gap: '8px' }}>
                        <button
                            onClick={handleCopy}
                            className="submit-button"
                            style={{ margin: 0 }}
                            aria-live="polite"
                        >
                            {copied ? '✓ Copied!' : '📋 Copy'}
                        </button>
                        <button
                            onClick={handleDownloadPDF}
                            className="submit-button"
                            style={{ margin: 0 }}
                            disabled={downloading}
                            aria-live="polite"
                            aria-busy={downloading}
                        >
                            {downloading ? '⏳ Generating...' : '📄 Download PDF'}
                        </button>
                    </div>
                </div>
                <span className="report-title">Research Report</span>
                <h1 className="report-objective">{objective}</h1>
            </div>

            <div className="report-content" ref={reportRef}>
                <ReactMarkdown>{report}</ReactMarkdown>
            </div>
        </div>
    );
}
