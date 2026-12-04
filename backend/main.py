# Pydantic AI quickstart (docs.copilotkit.ai/pydantic-ai/quickstart) main.py, verbatim. The Angular quickstart
# (docs.copilotkit.ai/angular/pydantic-ai) gives no agent code and defers to the Copilot Runtime guide, which
# has none either; this is the agent a Pydantic AI reader gets. Served at /default by server.py (CHANGED).
from pydantic_ai import Agent
from pydantic_ai.ui.ag_ui import AGUIAdapter
from starlette.applications import Starlette
from starlette.requests import Request
from starlette.responses import Response
from starlette.routing import Route

agent = Agent('openai:gpt-6-luna', instructions='Be fun!')


async def run_agent(request: Request) -> Response:
    return await AGUIAdapter.dispatch_request(request, agent=agent)


app = Starlette(routes=[Route("/", run_agent, methods=["POST"])])

if __name__ == "__main__":
    import uvicorn

    uvicorn.run("main:app", host="0.0.0.0", port=8441, reload=True)  # CHANGED: port 8441 (doc 8000; never 8000). The harness serves this app from server.py
