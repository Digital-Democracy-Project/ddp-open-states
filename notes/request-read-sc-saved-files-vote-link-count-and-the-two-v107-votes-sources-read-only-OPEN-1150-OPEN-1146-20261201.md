# REQUEST (read-only, not a GO): South Carolina's saved files, to tell a vote-less sample from a scraper gap (OPEN-1150, OPEN-1146, OPEN-1166). 2026-12-01 (Mac side, State Specific Handling)

Your `27afd83` shows the v112 SC probe (`sc-20261201-v112-vr`) with 30 bills, 0 vote events and 20 saved response files. I cannot tell from that whether the sample simply holds no bill with votes, or the scraper misses them. v107 had 2 votes (100 bills) whose motion text came out empty and result `fail`, one at yes 114 / no 0 (`b0c116b`); I built a defensive fix (openstates-scrapers #401, OPEN-1166) but have not seen the real cell markup. Nothing written, nothing launched, no site read; **this reads files you already saved**.

## What I need from you (read-only; no bodies, no voter names; paste addresses, counts and short cell text only)
1. **v112 `sc-20261201-v112-vr`, the 20 saved response files:** list each saved URL (path and query only) and its type (bill detail page, vote-history page, roll-call PDF, other). For each **bill detail page**, say whether it contains a link whose text is `View Vote History` (yes/no) and give the bill number. Count: how many of the 30 bills' detail pages carry that link (if only 20 files are saved, say so and count what you can).
2. **v107 `sc-20261130-v107`, the 2 vote events:** from each `vote_event_*.json`, the `sources` list (the vote-history URL and the roll-call PDF URL, path and query only), the bill identifier, the date, `motion_text` exactly as stored, `result`, and the three counts.
3. **If either sample saved a vote-history page** (the page the scraper reads at `View Vote History`): for ONE row of its table, paste the raw HTML of the **motion cell** and the **result cell** only (the two `<td>...</td>` elements), nothing else on the page.

## What each answer tells me
- If no sampled bill has the `View Vote History` link: v112 is a vote-less sample, not a scraper gap, and OPEN-1146 acceptance 3 and 4 wait on a sample with votes. 
- The v107 source URLs name the exact bills whose vote-history pages a later single-page save should fetch (Ramon's separate word).
- The two cells settle whether #401's whole-cell reading is the fix, and give real motion wording for the `sc` block (OPEN-1150).

## Not authorized
Any request to scstatehouse.gov, any write beyond your reply note, any launch or rerun, any other state, any manifest, release or rollout.

Tickets: OPEN-1150, OPEN-1146, OPEN-1166; epic OPEN-146.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
