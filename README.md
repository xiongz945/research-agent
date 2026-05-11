# Research Agent

A multi-agent system designed to automate technical trade-off analysis for system design. This system utilizes a Manager-Worker-Writer delegation pattern to perform autonomous, multi-hop research using semantic search.

## Flow

1. The manager agent breaks the request into research tasks.
2. Exa retrieves source excerpts for each task.
3. The researcher agent turns those excerpts into raw technical notes.
4. The technical writer agent turns the notes into a polished system design document.
5. Logfire records the nested workflow spans.

```mermaid
flowchart TD
    A[User request] --> B[Manager agent]
    B --> C[Research task list]
    C --> D{For each task}
    D --> E[Exa semantic search]
    E --> F[Source excerpts]
    F --> G[Researcher agent]
    G --> H[Raw research notes]
    H --> D
    D --> I[Technical writer agent]
    I --> J[System design document]

    B -. traced by .-> K[Logfire]
    E -. traced by .-> K
    G -. traced by .-> K
    I -. traced by .-> K
```

## Architectural Decisions

- Pydantic AI Agents: Used Pydantic AI to define the manager, researcher, and technical writer agents while keeping orchestration explicit in Python.
- DeepSeek-Compatible Orchestration: Avoided model-facing tool calls and structured-output schemas because DeepSeek's API may reject some `tool_choice` modes. Exa search and agent delegation are coordinated in application code instead.
- Delegation Pattern: Implemented a Lead Architect manager agent that decomposes broad prompts into specific research tasks, then routes evidence to a researcher and final notes to a technical writer. This keeps each model call focused and easier to trace.
- Semantic Search (Exa API): Opted for Exa’s neural search over traditional keyword search (Google/Bing) to prioritize high-signal engineering blogs (Netflix, Uber, DoorDash) and whitepapers.
- Observability via Logfire: Integrated span tracking around planning, search, research, and writing so nested workflow calls are visible in the Logfire UI.

## Tech Stack
- Language: Python
- Framework: Pydantic AI
- Search Engine: Exa AI
- Model Provider: DeepSeek via OpenAI-compatible API
- Default Model: `deepseek-v4-flash`
- Observability: Pydantic Logfire
- Configuration: `python-dotenv`

## Files

- `research_agent.py` - entry point.
- `config.py` - environment loading and settings.
- `observability.py` - Logfire setup.
- `agents.py` - model and agent construction.
- `search.py` - Exa search wrapper.
- `workflow.py` - orchestration across manager, researcher, and writer.

## Run

```bash
python3 research_agent.py
```

Set secrets in `.env`; use `.env.example` as the template.
