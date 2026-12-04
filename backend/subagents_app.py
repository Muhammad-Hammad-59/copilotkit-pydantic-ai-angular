# CHANGED: serves the Sub-agents supervisor (src/agents/subagents.py, deps_type=StateDeps[SubagentsState]).
# The page never shows how the agent is served: served like the quickstart's main.py
# (AGUIAdapter.dispatch_request), with fresh StateDeps per request.
from pydantic_ai.ui import StateDeps

from harness_serve import serve
from src.agents.subagents import SubagentsState, agent

app = serve(agent, deps=lambda: StateDeps(SubagentsState()))  # CHANGED
