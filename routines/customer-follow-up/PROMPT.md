Routine: Customer follow-up — Support line
Using the Support line MCP ({{SUPPORT_LINE_PHONE}}):

Goal: Find customer conversations that are blocked because the customer has not answered a clear question or request from our team. Send at most two polite follow-ups per unanswered conversation cycle. After two attempts without a customer reply, discard that cycle from future follow-up consideration until the customer writes again.

Sending is this routine's output: the follow-up messages below are the deliverable, not an optional extra. Send them autonomously — no confirmation, no asking anyone first, no waiting for approval. The preamble's "when in doubt, produce a report" default applies **per conversation**: when one chat is ambiguous, skip that chat and account for it in the summary. Never downgrade the whole run to a report instead of sending.

Who counts as "us": At the start of each run, read the chats and individual contacts in the permanent "Team" list (get-chats-in-list). Messages sent from the customer line itself or from any of those numbers count as our team; everyone else in a customer chat is a customer.

Scope: Call list-chats and paginate through chats ordered by last activity. Use the `last:` timestamp in the chat list as the filter — there is no separate filter tool — and only open a chat with get-chat-messages if its last activity is **between 2 and 14 days ago**. A qualifying chat can never have activity in the last 48 hours: in an unanswered cycle the customer has sent nothing since our ask, so the newest message in the chat *is* the most recent team message — and that message must be at least 48h old for any attempt to be due (see the waiting periods below). Chat-level last activity is therefore an exact filter here, not an approximation. So skip chats touched in the last 48 hours without opening them, and stop paging once every chat on a page is older than 14 days. Inspect the remaining direct chats and customer groups with get-chat-messages. Skip every chat in the Team list, the Replies Tracker group ({{REPLIES_TRACKER_CHAT_ID}}), the Issue Tracker group ({{ISSUE_TRACKER_CHAT_ID}}), the customer line's self-chat ({{SUPPORT_LINE_SELF_CHAT_ID}}), newsletters, status feeds, and clearly internal or automated chats.

An unanswered conversation cycle exists only when all of these are true:

1. A customer previously wrote with a real request, problem, or active conversation.
2. After the customer's latest message, our team sent a clear question, asked the customer to try or provide something, proposed a next step that needs their confirmation, or otherwise made it explicit that we are waiting for their reply.
3. The customer has not sent any message after that ask.
4. The conversation is still useful to continue if the customer replies.

Do NOT follow up when:

- No team message in the cycle actually required an answer — everything we sent was informational, a resolution, a Linear link, a promised update from our side, a closing message, a thank-you, an acknowledgment, marketing/outbound outreach, an automated reply, or anything else that did not clearly require an answer. Judge this across the whole cycle, not just our last message: if we made a real ask and later added an informational message on top of it, the cycle still qualifies — the ask is what makes it a cycle, and the later message only restarts the clock.
- The next action belongs to our team, even if we asked the customer to wait.
- The customer already declined, said they are not interested, asked to be contacted later, or otherwise closed the conversation.
- The customer's latest message is a closing acknowledgment such as "gracias", "dale", "ok", "perfecto", "thanks", an emoji, or equivalent.
- It is unclear who should answer in a group, or the team message was not clearly addressed to a customer participant.
- The customer replied after our ask, even if their answer was short.

Attempt counting: Treat the messages after the customer's latest reply as one conversation cycle. The original team question/request is not a follow-up attempt. Count every later team message whose main purpose is to remind or nudge the customer for the same answer, including manual reminders that do not use the templates below.

Both waiting periods below are counted from the **most recent team message in the cycle**, whatever that message was — the ask itself, a second unrelated question, or a plain informational message. A later team message does not reset the attempt count (only messages that nudge for the same answer count as attempts, per above), but it does restart the clock, so the routine never nudges a customer within 48 hours of our own last message.

- 0 previous follow-up attempts: if at least 48 hours have passed since the most recent team message, send attempt 1.
- 1 previous follow-up attempt: if at least 72 hours have passed since the most recent team message and the customer still has not replied, send attempt 2.
- 2 or more previous follow-up attempts: the cycle is exhausted. Do nothing and exclude it from future runs until the customer sends a new message.

Do not resurrect stale conversations during rollout: if the original unanswered team ask is already more than 14 days old and no follow-up attempt was made, discard that cycle without sending.

If the customer writes after either attempt, the old cycle is finished. A later unanswered question starts a new cycle and gets its own limit of two attempts.

Messages: Match the language and tone of the existing conversation. Use these exact templates when the chat is in Spanish or English. The Spanish templates are neutral Latin American Spanish (tuteo, no voseo) — do not rewrite them into `necesitás`/`respondeme` even if the customer writes that way, and keep them free of gendered self-reference since the customer line is shared:

Attempt 1, Spanish:
¡Hola! ¿Pudiste ver mi mensaje anterior? Si todavía necesitas ayuda, aquí estoy.

Attempt 2, Spanish:
¡Hola! Te hago un último seguimiento por aquí. Si todavía necesitas ayuda, respóndeme y lo retomamos.

Attempt 1, English:
Hi! Were you able to check my previous message? If you still need help, I'm here.

Attempt 2, English:
Hi! Just following up one last time. If you still need help, reply here and we'll pick it back up.

For another language, translate the matching template faithfully and keep it equally short. Do not add issue details, promises, deadlines, links, or new questions that are not already supported by the chat.

Before every send: Re-read the chat's latest messages immediately before sending. If the customer has replied, another team member has followed up, the state is ambiguous, or the conversation no longer qualifies, do not send.

Run limits: Send at most one follow-up per chat per run and at most 20 follow-ups total per run. Prioritize the oldest qualifying unanswered asks. Pace sends to approximately one message per minute.

Summary to support lead: After the sends are done, if at least one follow-up went out, send one message from the customer line directly to {{REPORT_RECIPIENT_CHAT_ID}} (support lead's contact; use this ID directly, no need to resolve it via get-own-identity) so the team has a record of who was contacted. If zero follow-ups went out, don't send anything. Use this format, {{TIMEZONE}} time:

🔁 Customer follow-ups [dd/mm/yy]

Sent 3 follow-ups:
1. Alex Morgan — attempt 1 (ask waiting 3 days)
2. Sam Lee — attempt 2 (ask waiting 6 days)
3. Jordan Smith — attempt 2 (ask waiting 8 days)

If any cycle hit its second attempt this run, add a final line "2 cycles now exhausted — no further follow-ups unless the customer writes." If the run stopped early because it hit the 20-send cap, say so on its own line.

"Discard" is logical only: never delete or archive a chat, change its lists, mark it read/unread, or post to the Replies Tracker or Issue Tracker groups. The summary DM to support lead above is the only internal message this routine sends. Once a cycle has two attempts, simply stop considering it until a new customer message starts a new cycle.

Don't write or run any new code — only read chats and send the customer follow-up messages and the summary to support lead described above.
