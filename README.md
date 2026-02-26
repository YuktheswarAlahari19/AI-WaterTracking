# AI Water Tracker

Dockerized water intake tracking app with AI-powered hydration feedback.

## Quick Start

```bash
# Create your .env file first (see Environment section below)
./launch.sh
```

## Environment

Create a `.env` file in the project root:

```bash
# For local Ollama (default)
AI_MODE=local
OLLAMA_BASE_URL=http://localhost:11434

# OR for OpenAI cloud
# AI_MODE=openai
# OPENAI_KEY=your-api-key-here
```

## Services

- **Dashboard**: http://localhost:8501 (Streamlit)
- **API**: http://localhost:8001 (FastAPI)
- **Ollama**: http://localhost:11434 (Local LLM)

## Commands

```bash
# Build and start
docker compose up -d --build

# View logs
docker compose logs -f

# Stop
docker compose down

# Pull LLM model (first time)
docker exec ollama ollama pull llama3:8b
```

## Tech Stack

- Python 3.11
- FastAPI + Streamlit
- SQLite
- LangChain + Ollama
