# REQUEST, READ-ONLY, NOT A GO (counts only; nothing written): what the broker and the knowledge base already hold for the New Hampshire 2026 bills, so Ramon can decide whether a sponsor write should move `updated_at`

## What I need from you
1. **Broker: how many New Hampshire 2026 bills already have a bill-event cursor** (the broker's per-bill alert memory, model `BillEventCursor`), and how many of those hold at least one sponsor id. One count each, plus the same two counts for the bills below.
   - Bills with no primary sponsor on production (the 22): HB 1036, 1047, 1078, 1179, 1192, 1193, 1258, 1281, 1288, 1303, 1310, 1328, 1468, 1539, 1622, 1718, 1742, 1744, 1758; HR 25, 46, 48.
   - HCR 12.
2. **Broker: is the `bill.sponsor_added` event type switched on for New Hampshire** (are there subscribers or a delivery route for it for this state)? Yes, no or "not known", one line.
3. **Broker: has the broker's change check read New Hampshire 2026 bills in the last 7 days** (its last run time for this state and the watermark it holds), and does the nightly re-sync of every tracked bill still run (the notes say it stops on 2027-01-01)?
4. **Knowledge base: for New Hampshire 2026, how many bills have a version record in the embedding cache** (the per-bill record `ddp-sync` keeps), and does New Hampshire have the chatbot (LegBot) enabled? One count and one yes/no.
5. **Say plainly that you wrote and ran nothing.**

## Why
A sponsor insert that also moves the bill's `updated_at` makes the broker re-read the bill; for a bill that already has an alert cursor the code then announces each new sponsor (`bill.sponsor_added`). Without the move, the broker does not see the new sponsors until the bill next changes. Which of the two is acceptable depends on these answers.

## Not authorized
Any write, cursor edit, sync, alert send, scrape or run of the tool.

Voatz off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
