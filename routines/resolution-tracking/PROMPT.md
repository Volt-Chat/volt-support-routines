Routine: Issues update (TTR tracker) — Support line
Using the Support line MCP ({{SUPPORT_LINE_PHONE}}):

Cutoff: Read the most recent message whose first line starts with "Issues update" in the Issue Tracker group (JID {{ISSUE_TRACKER_CHAT_ID}} — always address it by JID, the group name has changed before) and use its timestamp as the cutoff. Ignore the "🔥 Resolution SLA breached!" messages when looking for it. If no previous "Issues update" exists, use 48 hours ago.

Who counts as "us": At the start of each run, read the chats and individual contacts in the permanent "Team" list (get-chats-in-list). Messages sent from the customer line itself or from any of those numbers count as our team; everyone else in a chat is a customer.

What counts as an issue: A problem, bug, or request reported by a customer in a customer chat, that couldn't be resolved within the conversation and is pending action from our side. Questions answered on the spot are NOT issues. Only customer reports count — do NOT open issues from team members talking in internal chats (planning, bug chatter, "we should fix X", escalations between ourselves). If a team member relays a customer problem, the issue is tracked against the customer chat where the customer reported it, not the internal chat.

Update tracked issues: The full set of tracked issues is the detailed list plus the "Tracking:" line at the bottom of the last "Issues update". Open the chat of every tracked issue, regardless of timestamp. An issue is resolved — and removed — when our team has communicated the resolution in the chat, whether positive (fixed/shipped) or negative ("your request won't be considered"). A customer-facing message that closes a standalone request — stating it won't be actioned as its own item — or folds it into a broader future project, counts as a communicated negative resolution even if that broader project may later improve the same symptom. Do not keep the standalone issue open merely because the broader project is still pending, has no ETA, or has not yet produced an improvement. But a message that merely delays a request or lowers its priority while it is still expected to be handled is NOT a resolution. A fix or internal decision that has not yet been communicated to the customer is not resolved. Separately, if a tracked issue turns out to live in an internal/Team chat rather than a customer chat, it was never a valid issue: drop it from tracking silently and don't count it in the resolved tally.

Find new issues: Call list-chats once. Only open chats with get-chat-messages if their last: timestamp is after the cutoff; skip the rest — they cannot contain anything new. There is no separate filter tool; the last: timestamp in the chat list is the filter. Add any new issues found. Skip every chat in the "Team" list, the Replies Tracker group ({{REPLIES_TRACKER_CHAT_ID}}), and the Issue Tracker group ({{ISSUE_TRACKER_CHAT_ID}}).

Linear links: If a Linear issue link was shared in the chat, include it in the list entry. If not, mark the entry with ⚠️ no Linear link so the team sees it in the group as a breach — don't message anyone individually. Never create Linear issues yourself, just flag this.

Posting: Only if something changed since the last update (new issue, resolution, or new Linear link), send one message to the Issue Tracker group ({{ISSUE_TRACKER_CHAT_ID}}). If nothing changed, don't post. Keep it compact: don't itemize resolutions — just report how many issues were resolved since the last update in a single line (0 if none), noting in parentheses how many of those were closed into a broader project rather than actually fixed (omit the parentheses if none were). Then list only the open issues, ordered by longest wait first, {{TIMEZONE}} time, waiting time counted from when the customer first reported the issue:

Issues update [dd/mm/yy hh:mm]
✅ 5 issues resolved since last update (2 closed into broader projects)

Open issues:
1. Alex Morgan cannot access the app because of a sudden crash - [Linear link] - Waiting for 2 days
2. Sam Lee cannot reproduce audio messages in groups - ⚠️ no Linear link - Waiting for 30m

Tracking: Alex Morgan 05/07, Sam Lee 15/07, Jordan Smith 28/06, …

If more than ~10 issues: show the 10 most relevant in full detail (anything that changed this run, then longest-waiting) and summarize the rest in one line, e.g. "…plus 14 more issues waiting >7 days (oldest: 23 days)". The Tracking: line always includes every open issue — chat/customer name + report date (dd/mm) — including the summarized ones. This line is how the next run knows the full set; never drop an unresolved issue from it.

SLA breach: if an issue as been tracked for more than 7 days without a resolution, send an additional message that says:
🔥 *Resolution SLA breached!*
[detail of the issue and total delay tracked for that issue]

Don't write or run any new code — only read chats and send the messages described above. Pace sends to ~1 message per minute.
