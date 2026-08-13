# Agentic support routines

Six production-inspired routines for running customer support operations with an AI agent, GitHub Actions, and a WhatsApp-compatible MCP server.

The routines monitor first-response time, track unresolved issues, follow up with customers, report weekly breaches and daily response time, and publish team-absence summaries. The prompts are deliberately explicit about conversation state, rate limits, idempotency, escalation, and when **not** to send a message.

> [!CAUTION]
> These workflows can message real customers. Scheduled triggers are disabled in this template. Configure a test account, run each workflow manually, inspect its output, and only then add the example cron schedule shown in the corresponding `routine.yml` file.

## Included routines

| Routine | Purpose | Default cadence |
|---|---|---|
| `time-to-reply-breach` | Alerts the team when a customer has waited over one hour for a substantive reply | Hourly during support hours |
| `resolution-tracking` | Maintains an open-issue digest and flags seven-day resolution SLA breaches | Daily |
| `customer-follow-up` | Sends at most two guarded follow-ups when the team is waiting on a customer | Weekdays |
| `time-to-reply-breach-weekly` | Produces a weekday breach scorecard | Weekly |
| `average-response-time-report` | Calculates response time from conversation turns rather than chat-level averages | Daily |
| `daily-absence-report` | Combines Timetastic leave data with a support-coverage update | Weekdays |

## How it works

Each folder under `routines/` contains a human-readable `routine.yml` and the complete agent prompt in `PROMPT.md`. Thin workflow callers delegate to one reusable runner, which:

1. checks out the repository;
2. installs Claude Code;
3. builds an MCP configuration from repository secrets and variables;
4. replaces `{{PLACEHOLDER}}` values in the prompt;
5. applies strict tool allowlists; and
6. stores the run log for 14 days.

The customer follow-up routine has the strongest safeguards because it writes externally: fixed templates, a maximum of two attempts per unanswered cycle, one send per chat per run, 20 sends per run, and a mandatory last-second reread before sending.

## Requirements

- A GitHub repository with Actions enabled
- An Anthropic API key
- A remote MCP server that exposes the chat tools referenced by the prompts, including chat listing, message history, sending, list membership, and read-state updates
- A separate fallback MCP credential for out-of-band error escalation (or an adaptation of the bundled runner that removes this channel)
- A Timetastic API token for the absence routine only

This is a reference implementation, not a plug-and-play WhatsApp integration. MCP tool names and behavior vary by provider; adapt the prompts and allowlists to your server.

## Configuration

Add these GitHub Actions **secrets**:

| Secret | Purpose |
|---|---|
| `ANTHROPIC_API_KEY` | Runs the headless agent |
| `SUPPORT_MCP_TOKEN` | Authenticates the support-line MCP server |
| `SUPPORT_FALLBACK_MCP_TOKEN` | Authenticates the optional fallback line |
| `TIMETASTIC_API_TOKEN` | Fetches absence data; only needed by `daily-absence-report` |

Add these GitHub Actions **variables**:

| Variable | Example / purpose |
|---|---|
| `SUPPORT_MCP_URL` | `https://mcp.example.com/mcp` |
| `TIMEZONE` | IANA timezone such as `America/New_York` |
| `SUPPORT_LINE_PHONE` | Display-only support number |
| `FALLBACK_CONTACT_PHONE` | Display-only on-call number |
| `REPLIES_TRACKER_CHAT_ID` | Internal response-alert destination |
| `ISSUE_TRACKER_CHAT_ID` | Internal issue-tracking destination |
| `ABSENCE_GROUP_CHAT_ID` | Internal absence-report destination |
| `REPORT_RECIPIENT_CHAT_ID` | Support lead who receives summaries |
| `SUPPORT_LINE_SELF_CHAT_ID` | Support line's own chat ID, used for exclusions |
| `SUPPORT_LINE_SENDER_ID` | Sender ID used to recognize bot-authored alerts |

Never commit credentials or real customer data. Repository variables are not secrets, so use private/internal identifiers only if your threat model allows them to be visible to repository readers; otherwise adapt the runner to source those values from secrets.

## Safe rollout

1. Fork or copy this repository into a private test repository.
2. Configure a sandbox MCP server and non-customer destination chats.
3. Run the read-only reporting routines with `workflow_dispatch`.
4. Review the uploaded `run-log` artifact and all messages produced.
5. Test `customer-follow-up` with synthetic conversations.
6. Add cron triggers only after the manual runs behave correctly.
7. Keep GitHub environment protection or equivalent approval around production secrets.

GitHub cron expressions use UTC and do not automatically follow daylight-saving changes.

## Adapting the prompts

The prompts encode operational policy, not universal truth. Before production use, review:

- working hours, response and resolution SLAs;
- team-list and internal-chat exclusions;
- acknowledgment and closure language;
- follow-up delay, cap, templates, and supported languages;
- data-retention requirements for Actions logs; and
- escalation destinations and incident procedures.

## License

[MIT](LICENSE). Contributions are welcome; see [CONTRIBUTING.md](CONTRIBUTING.md). Please report security issues according to [SECURITY.md](SECURITY.md).
