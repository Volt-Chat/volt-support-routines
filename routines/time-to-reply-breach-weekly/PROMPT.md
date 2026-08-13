Routine: Weekly Time to Respond Breach Report — Support line

Using the Support line MCP ({{SUPPORT_LINE_PHONE}}):

Window: Compute the 7-day window ending now. Use the ISO timestamp from 7 days ago as `after:`.

Fetch: Call get-chat-messages on the Replies Tracker group ({{REPLIES_TRACKER_CHAT_ID}}), with `after: <7 days ago ISO timestamp>`, `limit: 200`, and no `query` param. Do not filter by text at the API level — the bot's alert header may change wording over time (e.g. "🔥 Time to respond breach", "🚨 Response delay alert", or a localized equivalent), and a literal text filter could silently drop older formats.

Identify breach alerts structurally, not by exact text: the sender is the support bot number ({{SUPPORT_LINE_PHONE}} / {{SUPPORT_LINE_SENDER_ID}}) and the message contains "chequeo automático" (or "demora"/"esperando...+1h"). Discard other messages from that same sender that aren't breach reports — plain acknowledgments ("done", "dale, gracias"), image-only messages, or unrelated digests (e.g. "Issues update").

Exclude weekend alerts: Weekend breach alerts are informational — they exist so someone waiting over the weekend still gets answered — and never count toward the weekly scorecard. Discard a qualifying message if either is true: it contains the token "#weekend", or its {{TIMEZONE}} timestamp falls on a Saturday or Sunday. The timestamp rule is the backstop: it catches weekend alerts posted before the "#weekend" marker existed, and any manual weekend run.

Tally: Total = the raw count of qualifying messages left in the window after that exclusion. Count each qualifying message once, even if it re-lists a client/incident that appeared in an earlier check-in this week — no deduplication, no "reingresa" logic.

Send: Send the summary from the customer line via send-message directly to {{REPORT_RECIPIENT_CHAT_ID}} (support lead's contact — use this ID directly, no need to resolve it via get-own-identity). Use this exact template:

📊 Time to respond breach — semana del {start_date} al {end_date}
Total de alertas: {N}

Where {start_date} and {end_date} are the 7-day window bounds (dd/mm, {{TIMEZONE}} time) and {N} is the tally above.

Don't write or run any new code — only read the Replies Tracker group and send the one message described above.
