# Backend: Pydantic AI over AG-UI

The harness's agent server: `server.py` mounts each agent's Starlette app on its own path, on port 8441 (the docs use 8000).

| File | What |
|---|---|
| `main.py` | The Pydantic AI quickstart's `main.py`, verbatim (port line `CHANGED:`). The Angular quickstart and its Copilot Runtime guide give no agent code. Served at `/default`: quickstart and guide pages. |
| `src/agents/subagents.py` | The Sub-agents page's agent, verbatim. Served at `/subagents` through `subagents_app.py` (fresh `StateDeps` per request). |
| `harness_serve.py` | `serve` / `group_app`: isolated mounts and `GET /health` (`CHANGED:`). |

## Run

```bash
cp .env.example .env      # set OPENAI_API_KEY
uv sync
uv run --env-file .env python server.py
```

`bash ../start-all.sh` starts it together with the runtime and the Angular apps.
