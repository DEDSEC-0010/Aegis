'use client';

import Link from 'next/link';

interface SidebarProps {
    currentPage?: 'research' | 'history';
}

export default function Sidebar({ currentPage = 'research' }: SidebarProps) {
    return (
        <aside className="sidebar">
            {/* Navigation Icons */}
            <nav className="sidebar-nav">
                {/* Research Icon */}
                <Link href="/" title="Research" aria-label="Go to Research">
                    <svg
                        className={`nav-icon ${currentPage === 'research' ? 'active' : ''}`}
                        viewBox="0 0 24 24"
                        fill="none"
                        stroke="currentColor"
                        strokeWidth="1"
                        aria-hidden="true"
                    >
                        <circle cx="11" cy="11" r="8" />
                        <path d="M21 21l-4.35-4.35" />
                    </svg>
                </Link>

                {/* History Icon */}
                <Link href="/history" title="History" aria-label="Go to History">
                    <svg
                        className={`nav-icon ${currentPage === 'history' ? 'active' : ''}`}
                        viewBox="0 0 24 24"
                        fill="none"
                        stroke="currentColor"
                        strokeWidth="1"
                        aria-hidden="true"
                    >
                        <circle cx="12" cy="12" r="10" />
                        <polyline points="12 6 12 12 16 14" />
                    </svg>
                </Link>
            </nav>

            {/* Vertical Brand */}
            <span className="sidebar-brand">AEGIS</span>
        </aside>
    );
}
