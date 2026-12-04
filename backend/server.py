# CHANGED: one process for every agent the harness needs, on port 8441 (docs: 8000, never used here).
# Each agent keeps the quickstart's own Starlette app, mounted on its own path; one broken page module
# cannot take the others down (harness_serve.group_app). GET /health for start-all.sh and CI.
#   /default    main.py (Pydantic AI quickstart agent): quickstart and every guide page
#   /subagents  src/agents/subagents.py (Sub-agents page supervisor)
import os

from dotenv import load_dotenv

from harness_serve import group_app

load_dotenv()  # ADDED: the quickstart's Agent reads OPENAI_API_KEY from the environment

app = group_app(
    "agents",
    [
        ("/default", "main", "app", True),
        ("/subagents", "subagents_app", "app", True),
    ],
)

if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=int(os.environ.get("PORT", "8441")))
