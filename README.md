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

1. **Clone and install:**
   ```bash
   cd d:\Aegis
   pip install -e .
   ```

2. **Configure environment:**
   ```bash
   cp .env.example .env
   # Edit .env with your Groq API key
   ```

3. **Get Groq API key (free):**
   - Visit [console.groq.com](https://console.groq.com)
   - Create account and generate API key

4. **Run the server:**
   ```bash
   uvicorn aegis.server:app --reload
   ```

5. **Test a query:**
   ```bash
   curl -X POST http://localhost:8000/research \
     -H "Content-Type: application/json" \
     -d '{"objective": "Analyze NVIDIA stock performance"}'
   ```

## Tech Stack

| Component | Technology |
|-----------|------------|
| LLM | Groq (Llama 3.1) |
| Orchestration | LangGraph |
| Vector DB | ChromaDB |
| API | FastAPI |
| Checkpointing | SQLite |

## Project Structure

```
src/aegis/
├── agents/          # Agent implementations
├── tools/           # Search, finance, code execution
├── state.py         # State schema
├── graph.py         # LangGraph orchestration
└── server.py        # FastAPI endpoints
```
