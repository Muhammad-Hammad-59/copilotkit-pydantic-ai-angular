#!/usr/bin/env bash
# HARNESS: starts every Pydantic AI + Angular server on its harness ports (QA-RULES §4: never 3000/8000).
#   8711 agent server (backend/server.py; doc: 8000): the Pydantic AI quickstart's main.py app at /default and
#        the Sub-agents page's agent at /subagents, each its own Starlette app. GET /health.
#   8710 Copilot Runtime (frontend/server.ts; doc: 8200), /threads mount with CopilotKit Intelligence
#   4340 ng serve (doc: 4200)
#   4341 ng serve for frontend-headless/ (Headless UI page only, in its own app so a compile break in its
#        verbatim code cannot take the other pages down)
# Keys: backend/.env (OPENAI_API_KEY), frontend/.env.intelligence (CPK_INTELLIGENCE_API_KEY); see .env.example.
cd "$(dirname "$0")"
mkdir -p logs

(cd backend && uv run --env-file .env python server.py > ../logs/backend-8711.log 2>&1) &
echo "waiting for the agent server on :8711 ..."
for _ in $(seq 1 90); do
  curl -sf http://localhost:8711/health > /dev/null 2>&1 && break
  sleep 2
done

(cd frontend && npx tsx server.ts > ../logs/runtime-8710.log 2>&1) &
(cd frontend && npm start > ../logs/angular-4340.log 2>&1) &
(cd frontend-headless && npm start > ../logs/angular-headless-4341.log 2>&1) &  # HARNESS: isolated Headless UI app
wait
