# Ask Aurora — Interactive Screen Guidance POC

An experimental broker portal demonstrating context-aware screen guidance and autonomous workflow execution. The local version uses Gemini to decide the next UI action; the browser validates and executes only supported actions. All records are fictional. This is not connected to the real Aurora application.

## Demonstration

- **Guided mode:** highlights the relevant controls and waits for the broker to act.
- **Autonomous mode:** observes the current DOM, selects an action, executes it and verifies the resulting state.
- **Human review:** prospect creation stops at the review screen; nothing is saved.
- **Technical inspector:** displays available controls, structured decisions, action history and token counts (live mode).

The standalone browser demonstration is in `docs/index.html`. Open it directly in a browser, or publish the `docs` folder through GitHub Pages if permitted. It uses a scripted decision engine and native CSS highlighting; no API key, Python server or live AI requests are required. The Gemini-powered version runs locally using the setup below.

## Screenshots

These screenshots were captured from the scripted browser demonstration, not from live Gemini responses or the actual Aurora portal.

### Guided navigation

The broker is shown the next control to select.

![Guided navigation](screenshots/01-guided-navigation.png)

### Dropdown option highlighting

The custom dropdown allows the exact option to be highlighted rather than only the field itself.

![Dropdown option highlighting](screenshots/02-dropdown-guidance.png)

### Autonomous prospect preparation

The demo navigates, fills supplied details and stops for review.

![Autonomous prospect review](screenshots/03-autonomous-prospect.png)

## Run the live Gemini version locally

Requirements: Python 3.10+, an eligible Gemini API key, and internet access. Node.js/npm is optional for Driver.js.

On Windows, from the project folder in PowerShell:

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Configure `GEMINI_API_KEY` and optionally `GEMINI_MODEL` in a local `.env` file using `.env.example` as a template. The default model is `gemini-3.5-flash-lite`; verify availability and quotas in your Google AI Studio project. Keep credentials outside Git and preferably outside synchronized folders. Do not expose a key in the HTML or in screenshots.

Optional: install the pinned Driver.js dependency using `npm install` (or `npm.cmd install` in Windows PowerShell).

Start the local backend:

```powershell
.\.venv\Scripts\python.exe server.py
```

Open http://localhost:8000 and select **Gemini · live**. Choose Guided or Autonomous execution. Keep the terminal running. For macOS/Linux, use `python3 -m venv .venv` and `.venv/bin/python` instead. If port 8000 is occupied, pass `--port 8080` to the server and open the corresponding URL.

For local offline testing, run the server with `--offline` and select **Test engine · scripted**, or open the standalone `docs/index.html` file.

## Example prompts

| Prompt | Expected result |
| --- | --- |
| Generate a client report for the last 30 days. | Navigate to reports, select a period and generate a sample report. |
| Prepare a prospect for Demo Construction with Public liability insurance. | Fill supplied details and stop at prospect review. |
| Generate a client report. | Ask for a report period; reply with `90 days`. |

Try the first prompt in Guided mode to see individual dropdown option highlighting. Use Stop agent to cancel further UI actions; a previously submitted provider request may still finish.

## Technical design

```text
User goal + current DOM
          |
          v
Decision engine (Gemini locally / scripted in browser demo)
          |
          v
Structured JSON decision
          |
          v
Validate action and target -> highlight / execute
          |
          v
Observe updated application state -> repeat or stop
```

The browser supplies stable control identifiers, supported actions, available options, application state and a short action history. The model returns `goal`, `action`, `target_id`, `value` and `message`. Application code validates the response; the model cannot execute arbitrary JavaScript. The loop has a 12-decision budget, repeat detection, cancellation and completion checks.

- `index.html`: local UI, DOM extraction, guided/autonomous loop, action validation and inspector.
- `server.py`: localhost Python backend, environment configuration, Gemini API request and schema validation.
- `package.json`: optional Driver.js dependency (autonomous highlighting). Guided mode uses native CSS, including the custom dropdown.
- `docs/index.html`: self-contained scripted browser demonstration for optional static hosting.

## Testing and limitations

The updated standalone demonstration was exercised in an in-memory Chromium browser: guided report generation with exact dropdown option highlighting, autonomous report generation and autonomous prospect review all passed. The screenshots above were captured during these scripted tests. Live Gemini behavior, latency, token cost and Driver.js runtime integration should be verified separately on the local installation; no live test count or measured savings are claimed here. The original `test_browser.py` predates the dropdown change and may need updating before reuse.

The POC supports two sample business workflows; it does not cover arbitrary Aurora operations. No RAG integration, real records, binding, payments or external communications are included. GitHub Pages can host the static demo, not the Python server. Full remote Gemini operation would need a separately deployed, authenticated backend and approved credential management. The localhost server is not production-ready.

## References

- [Gemini API pricing](https://ai.google.dev/gemini-api/docs/pricing)
- [Gemini structured outputs](https://ai.google.dev/gemini-api/docs/structured-output)
- [Driver.js installation](https://driverjs.com/docs/installation)
- [GitHub Pages publishing source](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site)
