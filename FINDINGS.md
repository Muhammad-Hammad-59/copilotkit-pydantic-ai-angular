# Findings: CopilotKit docs, Pydantic AI + Angular

Open doc defects for https://docs.copilotkit.ai/angular/pydantic-ai (Angular pages). Page statuses come from the team's QA status document (pipeline workspace `2-shared/team-doc/team-testing-doc.docx`, "Pydantic AI → Angular Guides"), not from probes; each ❌/⚠️ entry below carries that document's reason. Numbers are stable IDs (code cites `FINDINGS.md #N`); gaps are removed findings.

Stack: `@copilotkit/angular`, `@copilotkit/runtime`, `@copilotkit/core`, `@ag-ui/client` at npm `latest` in CI (installed versions in `frontend/VERSIONS.md` per run), `@angular/core` 22 · `pydantic-ai-slim[ag-ui,openai]` 2.x, Starlette, uvicorn, model `gpt-6-luna` · Node 22+, npm, Python 3.13 (uv) · docs snapshot 2026-12-04.

## Dev blockers (seen with `ng serve` and normal use of the page)

### [Headless UI](https://docs.copilotkit.ai/angular/pydantic-ai/custom-look-and-feel/headless-ui)
**#6 The page's headless chat does not compile with `ng serve` on the doc's own install.**
- **Doc:** `await this.copilotKit.core.runAgent({ agent });` (agent from `injectAgentStore("default")`), with the quickstart's `npm install @copilotkit/angular @angular/cdk @copilotkit/runtime`.
- **Error:** `TS2739: Type 'AbstractAgent' is missing the following properties from type 'AbstractAgent': _threadId, …` at the `runAgent` line (`expected type comes from property 'agent' … on type 'CopilotKitCoreRunAgentParams'`); `ng serve` never serves the app.
- Cause: `@copilotkit/angular` 0.6.0 (latest) pins `@ag-ui/client` 1.0.2, while `@copilotkit/core` (`^1.79.1`, now 1.91.0) uses `@ag-ui/client` 1.0.5.
- The team status doc has this page ✅; set ❌ on this evidence with the owner's go-ahead (2026-12-04).
- HARNESS: the page runs in its own app (`frontend-headless/`, :4341, unpatched) so the error cannot take the other pages down.

### [Shared State](https://docs.copilotkit.ai/angular/pydantic-ai/shared-state)
**#3 Shared state does not work as documented.**
- **Team status doc:** ❌ Not working.
- **Doc:** the page shows only the Angular side (`injectAgentStore` read, `agent.setState` write); it gives no Pydantic AI backend (`StateDeps`) that reads or writes the shared state.

### [Agent Read-Only Context](https://docs.copilotkit.ai/angular/pydantic-ai/shared-state/agent-readonly)
**#4 The agent does not use the read-only context as documented.**
- **Team status doc:** ❌ Not working.
- **Doc:** `connectAgentContext` / `CopilotKitAgentContext` on the Angular side only; no Pydantic AI backend step is shown.

### [Pausing the Agent for Input](https://docs.copilotkit.ai/angular/pydantic-ai/human-in-the-loop/useInterrupt)
**#1 No Pydantic AI backend that pauses is shown.**
- **Team status doc:** ❌ "No PydanticAI backend code or setup instructions are provided."
- **Doc:** "When the backend agent pauses for input" and `injectInterrupt<ReviewRequest>("default")`; the quickstart's `default` agent never interrupts, so nothing appears.

### [Headless Interrupts](https://docs.copilotkit.ai/angular/pydantic-ai/human-in-the-loop/headless)
**#2 No Pydantic AI backend that interrupts is shown, and the `ticketing` agent is never registered.**
- **Team status doc:** ❌ "No PydanticAI backend code or setup instructions are provided."
- **Doc:** "When the backend agent emits an AG-UI interrupt" and `injectAgentStore("ticketing")`.
- HARNESS: `ticketing` is mapped to the quickstart agent so the page loads; it never interrupts.

### [Sub-agents](https://docs.copilotkit.ai/angular/pydantic-ai/multi-agent/subagents)
**#5 The delegation log stays empty (⚠️: the supervisor and its sub-agents run).**
- **Team status doc:** ⚠️ "Implemented as documented, but the delegation log stays empty because sub-agent state changes are not emitted as AG-UI events in pydantic-ai."
- **Doc:** `src/agents/subagents.py` writes `ctx.deps.state.delegations` inside the delegation tools; the page says "the supervisor's tool calls mutate `delegations` as they happen, and the frontend renders every new entry live", but Pydantic AI emits no state event for those mutations.

## Minor notes

- Quickstart: the Angular page gives no Pydantic AI agent code; its backend step defers to the Copilot Runtime guide, which shows only a Next.js route and `BuiltInAgent`. The harness uses the Pydantic AI quickstart's `main.py` (`backend/main.py`) and a Node runtime (`frontend/server.ts`).
- Tool Call Rendering: the weather tool fetches `/api/weather`, which the page leaves to the reader; without it the card's result is the app's `index.html` (CI take 2026-12-04).
- Multi-Agent Flows: the only snippet is React (`<CopilotKit agent="…">`); the Angular way is only the last sentence ("give each chat component … its own `agentId`").
- WebMCP: "Keep one tool private" shows a React `DeleteOrder.tsx` (`useFrontendTool`) on the Angular page; `searchOrders` is never defined.
- Sub-agents: the Angular snippet is a class fragment (`readDelegations`, `subAgentRendererConfig` never defined).
- "Next steps" links drop `/pydantic-ai` (e.g. `/angular/prebuilt-components`).

## Build-only
