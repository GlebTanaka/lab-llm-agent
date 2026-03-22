# lab-llm-agent

A minimal coding agent built as a learning project.
Goal: understand how agentic coding tools work internally.

## Concepts covered
- Repo scanning and file discovery
- Repo maps (compact repo summaries for LLMs)
- Context assembly (what to include in the prompt)
- Tool use (how agents take actions)
- The agent loop (the core while-loop of every agent)

## Milestones

| Milestone | Description | Modules | Status |
|---|---|---|---|
| 1 — Project Skeleton | Architecture design + file discovery | `scanner.py` | Done |
| 2 — Repo Map | Summarize the repo into something LLM-readable | `repo_map.py` | Done |
| 3 — LLM Integration | Connect to the Anthropic API | `llm.py` | Done |
| 4 — Tool Use | Give the agent the ability to act | `tools.py`, `context.py` | Done |
| 5 — Agent Loop | Tie everything into a working agent | `main.py` | Done |

## Milestone 5 — Agent Loop

### main.py
The top-level entry point. Wires all modules together into a working agent.

Runs a `while True` loop:
1. Send user message + tools to the LLM
2. If `stop_reason == "end_turn"` → print the text and stop
3. If `stop_reason == "tool_use"` → run each requested tool, append results, loop again

Tool calls are printed as `[tool] name(input)` so you can follow what the agent is doing.

**Run it:**
```
uv run python main.py
```

---

## Milestone 4 — Tool Use

### tools.py
Defines the tools the LLM can call (`TOOLS`) and executes them (`run_tool`).
Currently supports `read_file` and `list_files`.
The LLM never runs code itself — it asks for a tool, we run it, we send back the result.

### context.py
Builds the system prompt by embedding a live repo map.
The LLM uses this to understand the project structure before deciding which files to read.

**Smoke tests:**
```
uv run python tools.py
uv run python context.py
```

---

## Milestone 3 — LLM Integration

### llm.py
Thin wrapper around the Anthropic API. Sends a message list (with optional tools) and returns
the raw response object. The caller checks `response.stop_reason` to decide what to do next.

**Requirements:** `ANTHROPIC_API_KEY` environment variable must be set.

**Smoke test:**
```
uv run python llm.py
```

---

## Milestone 2 — Repo Map

### repo_map.py
Takes the flat file list from `scanner.py` and renders it as an indented file tree.
Two steps: build a nested dict from paths, then render it as a string.
This is what gets included in the LLM prompt so it understands the repo structure.

**Try it:**
```
python repo_map.py /path/to/any/repo
```

---

## Milestone 1 — Project Skeleton

### scanner.py
Walks a directory tree and returns a filtered list of relevant file paths.
Prunes noisy directories (`.git`, `node_modules`, etc.) and skips binary/generated files.

**Try it:**
```
python scanner.py /path/to/any/repo
```
