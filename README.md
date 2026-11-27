# Multi-Agent AI Wedding Planner

A main planner agent delegates web research to two specialist sub-agents (venues; vendors/budget/timeline) using Tavily search, via OpenRouter.

## Structure

```
src/multi_agent_ai_wedding_planner/
  agents.py   # sub-agents + delegation tools
  models.py   # OpenRouter chat model
  prompts.py  # all prompts
  tools.py    # Tavily search tool
  cli.py      # command-line planner
  app.py      # Streamlit UI
```

## Setup

Create `.env`:

```
OPENROUTER_API_KEY=...
TAVILY_API_KEY=...
```

```powershell
uv sync
```

## Run

```powershell
# CLI
uv run multi-agent-ai-wedding-planner

# Streamlit UI
uv run streamlit run src/multi_agent_ai_wedding_planner/app.py
```
