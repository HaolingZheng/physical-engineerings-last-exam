# PLE Engineering Agent Harness

This repository is a complete, reproducible PLE submission based on the Pi coding
agent and `google-cloud/claude-opus-5-5`. It treats each engineering task as a
small software project: inspect the entire project folder, route work through
the task-container tools, calculate with scripts, verify the result, and leave
the requested deliverable at the exact path from the instruction.

## Architecture

```text
PLE evaluator (WebSocket)
        |
        v
serve.py -> taskbridge.Session -> local Relay -> task container (/app)
        |
        v
Pi agent (isolated home, max reasoning)
        |  read/write/edit/bash + MCP tools
        v
engineering project files -> calculations / CAD / IFC / reports -> verification
```

The harness keeps the model endpoint and task filesystem separate. `taskbridge.py`
implements the competition protocol, cancellation, usage reporting, and MCP
relay. `task-tools.ts` replaces Pi's local file and shell tools with relay-backed
versions, so the agent can work on PDFs, CAD/IFC files, spreadsheets, scripts,
and cross-file references inside the task container without network access.

The agent instruction emphasizes five gates:

1. Parse the acceptance criteria and enumerate all files and formats.
2. Extract source values with provenance before calculating.
3. Use dimensionally checked scripts and an independent sanity check.
4. Create the requested deliverable early, then reopen and validate it.
5. Finish before the deadline with a concise path-by-path summary.

## Repository files

| File | Purpose |
|---|---|
| `submission.yaml` | Model, install command, and WebSocket serve command |
| `serve.py` | Competition WebSocket entrypoint |
| `harness.py` | Isolated Pi session, model configuration, telemetry, and engineering prompt |
| `task-tools.ts` | Relay-backed read/write/edit/bash tools and MCP routing |
| `taskbridge.py` | PLE protocol, cancellation, file I/O, exec, HTTP, and usage frames |
| `artifacts/` | 29 committed public-dev outputs produced by this harness |

## Verification

The committed `artifacts/manifest.json` contains all 29 development tasks. Its
baseline mean reward is **0.4912**; 27/29 tasks produced usable deliverables.
The zero-score and missing-output tasks are retained in the manifest so failures
remain auditable rather than hidden. The competition kit accepts documentation-only
README changes without invalidating the artifact provenance; any code or model
change must be followed by a fresh `eval/run.py` run.

From a Linux/macOS checkout beside the PLE repository:

```bash
uv run python -m kit check /path/to/this/repository
uv run python eval/run.py /path/to/this/repository
uv run python -m kit artifacts /path/to/this/repository
```

The submitted commit includes `submission.yaml`, `serve.py`, `harness.py`,
`LICENSE`, and unpacked `artifacts/` as required by the competition.
