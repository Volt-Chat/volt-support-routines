# Routine format

Each routine contains:

- `routine.yml`: descriptive metadata and the intended local-time schedule;
- `PROMPT.md`: the complete policy and task prompt executed by the agent.

Workflow files under `.github/workflows/` supply the runtime limits and tool allowlists. All public workflow callers are manual-only by default. The `schedule` field in `routine.yml` is documentation; translate it to UTC and add it to the matching workflow only after sandbox testing.

Placeholders such as `{{ISSUE_TRACKER_CHAT_ID}}` are rendered from GitHub Actions variables by `.github/scripts/render_prompt.py`. Rendering fails if any placeholder is missing, preventing a half-configured routine from running.

`customer-follow-up` is the only routine that writes to customers. The other routines report to an internal group or lead. Preserve its send caps, fixed templates, attempt reconstruction, and immediate pre-send reread when adapting it.
