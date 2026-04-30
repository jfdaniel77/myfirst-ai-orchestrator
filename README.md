# MyFirst AI Orchestrator

A CrewAI-based multi-agent system for automated task execution, powered by Ollama (LLama 3) with Redis-backed memory.

## Architecture

```
┌─────────────┐     ┌─────────────┐     ┌─────────────┐
│   Streamlit │────▶│  FastAPI    │────▶│   Ollama    │
│      UI     │     │   Backend   │     │   (LLM)     │
└─────────────┘     └─────────────┘     └─────────────┘
                           │
                           ▼
                    ┌─────────────┐
                    │    Redis    │
                    │   (Memory)  │
                    └─────────────┘
```

## Components

| Component | Description |
|-----------|-------------|
| **Ollama** | Local LLM service running Llama 3 |
| **Redis** | Memory store for agent state |
| **FastAPI** | REST API backend (port 8000) |
| **Streamlit** | Web UI (port 8501) |

## Quick Start

```bash
# Start all services
./run.sh

# Stop all services
./stop.sh
```

## API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/run` | POST | Execute a task through the agent pipeline |
| `/health` | GET | Health check |

## Project Structure

```
.
├── app/
│   ├── api.py          # FastAPI endpoints
│   ├── llm.py          # LLM client
│   ├── main.py         # Agent orchestration
│   ├── memory.py       # Redis memory management
│   └── agents/
│       ├── base_agent.py
│       ├── evaluator.py
│       ├── planner.py
│       ├── researcher.py
│       └── writer.py
├── ui/
│   └── streamlit_app.py
├── docker-compose.yml
├── Dockerfile
├── requirements.txt
├── run.sh
└── stop.sh
```

## Requirements

- Docker
- Docker Compose

## Environment

The application uses the following environment variables:
- `OLLAMA_HOST` - Ollama service URL (default: `http://ollama:11434`)
- `REDIS_HOST` - Redis service URL (default: `redis`)