// WebMCP (https://docs.copilotkit.ai/angular/pydantic-ai/webmcp), "Expose every tool", verbatim.
// Kept out of src/: the demo app has its own app.config.ts (one provider per app); this is the page's
// alternative provider setup, shown in the IDE tab.
import { ApplicationConfig } from "@angular/core";
import { provideCopilotKit } from "@copilotkit/angular";

export const appConfig: ApplicationConfig = {
  providers: [
    provideCopilotKit({
      runtimeUrl: "/api/copilotkit",
      defaultWebMCPTools: true,
    }),
  ],
};
