Routine: 🔥 Time to respond breach — Support line
Using the Support line MCP ({{SUPPORT_LINE_PHONE}}):

Scope: Check all chats (direct and groups) with message activity in the last 24 hours. Additionally, read the recent "🔥 Time to respond breach" messages in the Replies Tracker group and re-check every chat mentioned there, even if it has no activity in the last 24 hours — a previously flagged breach stays under watch until a qualifying team reply is sent. An unresolved issue that already received a qualifying reply is not a time-to-respond breach. Skip the Replies Tracker group itself and any chat that belongs to the "Team" list.
Who counts as "us": At the start of each run, read the individual contacts in the "Team" list (get-chats-in-list). Messages sent from the customer line itself or from any of those numbers count as our team; everyone else in a chat is a customer.
Conversation state: Determine whether the customer's latest message that requires a response has received a qualifying team reply. A qualifying reply is any substantive team message that acknowledges or addresses the customer's request. It does not need to resolve the issue. Messages such as "we're checking with the team and will update you" count as a response and stop the time-to-respond clock.

New: The customer wrote and no qualifying team reply has been sent → breach after 1 hour.
Active: After a qualifying team reply, the customer sent another message that requires a response → start a new response clock from that customer message; breach after 1 hour.
Waiting on team follow-up: The team replied and promised to investigate or provide an update, but the issue remains unresolved → not a time-to-respond breach. Follow-up and resolution delays belong to the resolution-tracking routine.
Finished: The issue was resolved, the conversation was explicitly closed, or the customer only sent an acknowledgment such as "gracias", "dale", "👍", or an emoji.

Important: Do not use issue resolution, fulfillment of a promised follow-up, escalation status, or the presence of a Linear issue link to determine a time-to-respond breach. Those factors belong to resolution tracking. Once a qualifying team reply is sent, the response clock stops.


Alerting: If there are breaches, send one single message from the customer line to the "Replies Tracker" group (JID {{REPLIES_TRACKER_CHAT_ID}}), listing per customer: chat name, what they need (one line), and how long they've been waiting. Everything about detection stays the same on weekends — only the title of the message changes:

On Monday–Friday ({{TIMEZONE}}), title it "🔥 Time to respond breach".
On Saturday and Sunday ({{TIMEZONE}}), title it "🔥 Time to respond breach — fin de semana (no cuenta para el scorecard) #weekend". Weekend breaches are still worth answering, so keep alerting exactly as on a weekday; the different title exists so the weekly report can leave them out of the tally. The literal token #weekend must appear in the message.

Rules to avoid spam:

If a chat was already reported in the last 3 hours and the customer hasn't written anything new, don't re-report it.
If a previously reported breach is still unanswered after those 3 hours, re-include it with the updated (longer) waiting time, so old breaches stay visible instead of silently aging out.


Don't write or run any new code — only read chats and send the alert messages described above.
