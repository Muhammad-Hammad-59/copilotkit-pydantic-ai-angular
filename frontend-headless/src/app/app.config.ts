// HARNESS: own Angular app for the Headless UI page only, kept in its own app as in the reference harness, where its verbatim code once failed `ng serve` and took the whole frontend down.
// Nothing here is patched.
import { ApplicationConfig, provideBrowserGlobalErrorListeners } from '@angular/core';
import { provideRouter } from '@angular/router';
import { provideCopilotKit } from '@copilotkit/angular';

import { routes } from './app.routes';

export const appConfig: ApplicationConfig = {
  providers: [
    provideBrowserGlobalErrorListeners(),
    provideRouter(routes),
    // quickstart : connect to copilot runtime start
    provideCopilotKit({
      runtimeUrl: 'http://localhost:8440/api/copilotkit', // HARNESS: doc says :8200, runtime runs on 8440 (workspace port plan)
    }),
    // quickstart : connect to copilot runtime end
  ],
};
