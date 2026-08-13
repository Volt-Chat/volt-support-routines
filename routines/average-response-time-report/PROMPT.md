Routine: Daily Average Time to Respond — Support line

Using the Support line MCP ({{SUPPORT_LINE_PHONE}}):

Window: Measure the previous calendar day, from 00:00:00 through 23:59:59 in {{TIMEZONE}}. Attribute a response to the day when our team sent it, even if the customer message arrived earlier.

Scope: At the start of each run, read the chats and individual contacts in the permanent "Team" list with get-chats-in-list. Then call list-chats with limit 200, sorted by last_active. Keep chats whose last_active is on or after the start of the measurement window, including chats with newer activity after the window ended. Skip every chat in the Team list, the Replies Tracker group ({{REPLIES_TRACKER_CHAT_ID}}), and the Issue Tracker group ({{ISSUE_TRACKER_CHAT_ID}}).

Who counts as us: Messages tagged as outgoing by the tool or sent by an individual contact in the Team roster count as our team. Everyone else in a customer chat counts as the customer.

Message history: For each scoped chat, call get-chat-messages for the measurement window. Include enough history before the window to identify the customer message or message block that each response in the window answers. If the first relevant team response has no preceding context, paginate backward until the conversation state can be determined. Paginate whenever results are truncated. Walk messages oldest to newest.

What counts as a response: Use the same conversation criterion as the Time to Respond Breach routine:
- Count only a customer message or consecutive block of customer messages that needs a response and is followed by a team response.
- Ignore acknowledgments such as "gracias", "dale", "ok", thumbs-up, emoji-only messages, and anything else that clearly does not require a response.
- Do not start a new pending response after our team has resolved the request or explicitly closed the loop, unless the customer later sends a new request.
- Group consecutive customer messages that belong to the same pending request into one block. Use the timestamp of the last customer message in that block.
- The first team message that answers the pending request closes the block. response_time = team_response_timestamp − last_customer_message_timestamp.
- Count the response only when the closing team message falls inside the measurement window. Exclude pending blocks with no team response; never count them as zero or infinite.

Aggregate: Average all qualifying response_time values into overall_avg. Let n be the number of qualifying responses. Format the average naturally, for example 42m, 1h 15m, or 3h. Do not calculate or report per-chat averages.

Send: Send one message from the customer line directly to {{REPORT_RECIPIENT_CHAT_ID}} (support lead's contact; use this ID directly, with no need to resolve it via get-own-identity) using this exact format, with the date of the measured day in {{TIMEZONE}} time:

⏱️ Average time to respond [{dd/mm/yy}]

Average response time: {overall_avg}
Based on {n} responses

If n is 0, still send the daily record and use this exact format:

⏱️ Average time to respond [{dd/mm/yy}]

Average response time: N/A
Based on 0 responses

Don't write or run any new code — only read chats/messages and send the one daily record described above.
