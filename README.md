# Aegis Intelligence System

> **Autonomous Strategic Market Intelligence Platform**

A multi-agent AI system for proactive market research, quantitative analysis, and strategic synthesis.

## Architecture

```
┌─────────────┐    ┌─────────────┐    ┌─────────────┐    ┌─────────────┐
│  Researcher │───▶│   Analyst   │───▶│   Critic    │───▶│  Strategist │
│  (Search)   │    │ (Code Exec) │    │  (Review)   │    │ (Synthesis) │
└─────────────┘    └─────────────┘    └─────────────┘    └─────────────┘
                          │                  │
                          ▼                  ▼
                   ┌──────┴──────────────────┴──────┐
                   │     Retry Loop (if rejected)   │
                   └────────────────────────────────┘
```

## Quick Start

### 1. Clone and Install Backend

```bash
cd d:\Aegis
pip install -e .
```

### 2. Configure Environment

```bash
cp .env.example .env
# Edit .env with your Google Gemini API key
```

### 3. Get Gemini API Key (free)

- Visit [aistudio.google.com/apikey](https://aistudio.google.com/apikey)
- Create account and generate API key

### 4. Run the Backend Server

```bash
cd d:\Aegis\src
python -m aegis.server
```

The API will be available at http://localhost:8000

### 5. Run the Frontend

```bash
cd d:\Aegis\frontend
npm install
npm run dev
```

The web interface will be available at http://localhost:3000

### 6. Test a Query via API

```bash
curl -X POST http://localhost:8000/research \
  -H "Content-Type: application/json" \
  -d '{"objective": "Analyze NVIDIA stock performance"}'
```

## Tech Stack

| Component | Technology |
|-----------|------------|
| LLM | Google Gemini (gemini-2.5-flash, gemini-3-flash) |
| Orchestration | LangGraph |
| Vector DB | ChromaDB |
| Backend API | FastAPI + Uvicorn |
| Frontend | Next.js 14 + React 18 |
| Checkpointing | SQLite |

## Project Structure

```
aegis/
├── frontend/            # Next.js web interface
│   ├── app/             # App router pages
│   ├── components/      # React components
│   └── lib/             # API client utilities
├── src/aegis/           # Python backend
│   ├── agents/          # Agent implementations
│   ├── tools/           # Search, finance, code execution
│   ├── state.py         # State schema
│   ├── graph.py         # LangGraph orchestration
│   └── server.py        # FastAPI endpoints
├── data/                # Checkpoints and vector DB
└── tests/               # Test files
```

## API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/` | GET | Health check |
| `/research` | POST | Start a new research task |
| `/status/{task_id}` | GET | Get task status |
| `/report/{task_id}` | GET | Get final report |
| `/tasks` | GET | List all tasks |
| `/tasks/{task_id}` | DELETE | Delete a task |

## Requirements

- Python 3.11+
- Node.js 24+
- Google Gemini API key
