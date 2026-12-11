# Ask Aurora — autonomous screen guidance POC

A local, fictional broker portal with a real Gemini decision engine and an independent browser action executor. This is not connected to Aurora or any real client records.

## Run on Windows (or macOS/Linux)

1. Extract this ZIP, open the extracted folder in VS Code, and open a terminal in that folder.
2. Make sure Python 3.10+ is installed (`python --version`, or `py --version` on Windows).
3. Run `python server.py` (on Windows, `py server.py` is also fine).
4. Paste your Gemini API key at the hidden terminal prompt and press Enter. Nothing appearing while typing/pasting is normal. The key is kept in the Python process, never embedded in HTML or saved to disk by this demo. You may alternatively set `GEMINI_API_KEY` in your terminal environment before starting.
5. Open http://localhost:8000 in Chrome or Edge. Keep the terminal running. Select **Gemini · live** and **Autonomous** (the defaults).
6. Try the two sample questions. Watch the highlighted control, action trace, DOM snapshot and token counts. Stop agent cancels further browser actions; an already submitted provider request may still finish.

No pip packages are required. The Python backend uses the standard library and calls the Gemini Developer API over HTTPS. Internet access and an eligible Google AI Studio API key are required for live mode. The default model is `gemini-3.5-flash-lite`; availability and quotas depend on your project. If that model is unavailable, use an eligible model listed in your AI Studio account by setting `GEMINI_MODEL` before starting the server (PowerShell: `$env:GEMINI_MODEL = "your-model-id"`; Bash: `export GEMINI_MODEL=your-model-id`). No automatic paid-model fallback is implemented. Check your project billing settings before testing.

If port 8000 is occupied, run `python server.py --port 8080` and open http://localhost:8080.

### Optional: enable actual Driver.js

Native CSS highlights work without extra installations. To also use Driver.js in autonomous mode, install Node.js/npm, then run `npm install` in the project folder and restart Python. The pinned dependency is served locally from `node_modules/driver.js/dist`; no CDN is required. The inspector reports the active highlight engine. Guided mode and requests for missing input use native highlighting so the broker can continue interacting with the chat. Driver.js integration is optional and was not runtime-tested here.

### Offline test mode

Run `python server.py --offline`, then select **Test engine · scripted**. Alternatively open `index.html` directly and select the test engine. It has deliberately limited predefined decision logic. Live mode does not silently fall back to it if Gemini fails.

## Suggested demo

- From Home, ask **Generate a client report for the last 30 days.** The agent should navigate, select the period, generate a fictional result and stop.
- Navigate manually to Quotes, then ask **Prepare a prospect for Demo Construction with Public liability insurance.** It should find the relevant route, fill the supplied information and stop on Review Prospect. Nothing is saved.
- Reset, then ask **Generate a client report**. The agent should ask which period is needed. Reply **90 days**. It can then resume.
- Switch to Guided to have the broker click each highlighted control instead.
- Use Stop agent during a run to cancel further actions. A model response with an unknown target or unverified completion is rejected.

## Design

`index.html`: mock UI, DOM snapshot, current application state, agent loop, validation, highlighting, click/fill execution, inspector. `server.py`: localhost-only HTTP server, API key handling, Gemini request and JSON-schema response. `package.json`: optional Driver.js dependency.

On each iteration the browser sends the goal, visible UI controls (stable IDs, labels, allowed action and available option values), current state and a short action trace to the backend. Gemini returns one JSON decision: `goal`, `action`, `target_id`, `value`, `message`. The browser checks the response, highlights the target, executes only allowlisted actions, observes the new state and repeats. Maximum 12 decisions per run, repeat detection, cancellation and actual UI completion checks are included. The live model is not given JavaScript execution access. The two supported workflows are described in the system prompt; there is no real RAG integration yet. Arbitrary Aurora workflows are not supported by this demo.

## Test status and limitations

Chromium tests executed using an in-memory HTML page: autonomous report, autonomous prospect review, guided report, missing-input pause/resume, and rejection of an invalid target from a mocked live response. Python server syntax checked. Actual Gemini API calls require your key and have not been tested here. Optional Driver.js loading and real localhost navigation were not browser-tested because this environment restricts browser navigation. A live server smoke test on your machine is the next step.

Only synthetic information should be entered. No policy binding, payment, email sending, or real record creation exists in this demo. Production would require authenticated backend APIs, user permissions, auditing, approved model deployments, accessible UI integration, security review and explicit approval for consequential actions. This localhost development server is not a production Azure deployment.

## References

- Gemini API pricing: https://ai.google.dev/gemini-api/docs/pricing
- Gemini structured outputs: https://ai.google.dev/gemini-api/docs/structured-output
- Driver.js installation: https://driverjs.com/docs/installation
