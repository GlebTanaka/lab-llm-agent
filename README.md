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
| 4 — Tool Use | Give the agent the ability to act | `tools.py`, `context.py` | Pending |
| 5 — Agent Loop | Tie everything into a working agent | `main.py` | Pending |

## Milestone 3 — LLM Integration

### llm.py
Thin wrapper around the Anthropic API. Takes a message list and returns the response text.
Deliberately minimal — no context building, no tool handling, just the API boundary.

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
