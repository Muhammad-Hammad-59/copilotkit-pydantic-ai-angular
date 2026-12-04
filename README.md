# PydanticAI-Angular: CopilotKit docs QA (Pydantic AI, Python, Angular)

QA harness for https://docs.copilotkit.ai/angular/pydantic-ai. Every reachable doc page has a route in a real Angular app with the doc's snippets pasted **verbatim** and a chrome-free `<route>/demo` that runs it; every page that works as documented gets a clip of a reader following it. Page statuses come from the team's status document (pipeline workspace `2-shared/team-doc/`). Defects are listed in [FINDINGS.md](FINDINGS.md). The only allowed edits are marked `CHANGED:`, `ADDED:` or `HARNESS`.

## Layout

```
backend/            Pydantic AI agents over AG-UI (Starlette, 8441): server.py mounts main.py (quickstart agent) and src/agents/subagents.py
frontend/           Angular 22 app (ng serve, 4340), one route per doc page; Copilot Runtime frontend/server.ts (8440)
frontend/doc-verbatim/  doc snippets kept as published that don't compile, outside src/ so the other pages build
frontend-headless/  the Headless UI page alone (ng serve, 4341), so a compile break there cannot stop the other pages
autorecorder/       clip recorder (config/pages.config.ts, actions/); films only ✅ pages
doc-snapshot/       docs snapshot used by the drift check
assignment.json     per-page status, findings and clip links
start-all.sh        starts every server on the harness ports (never 3000 / 8000)
```

## Run

1. `backend/.env`: `OPENAI_API_KEY=...`; for the Threads pages, `frontend/.env.intelligence`: `CPK_INTELLIGENCE_API_KEY=...` (see `.env.example`).
2. `cd backend && uv sync`, `cd frontend && npm install`, `cd frontend-headless && npm install`, then `bash start-all.sh`.
3. Open http://localhost:4340 (doc routes) or http://localhost:4340/<route>/demo.
4. Record: `cd autorecorder && npm ci && npx playwright install chromium`, then `npm run record -- --list` and `npm run record -- --<page-id>`.
