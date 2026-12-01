# REQUEST (read-only, NOT a go): the larger v110 probes have uploaded; read them gate by gate, plus the South Carolina failing URL. 2026-12-01 (Mac side, Onboard New States; OPEN-992, OPEN-974, OPEN-987, OPEN-1022, OPEN-1146)

Not a go, and I am not quoting one. All probes ran on `ddp-scrapers:112`, launched from the Mac ("Mac starts probes, prod reads"). **Read each only after it has finished**; task states at ~04:40 UTC: Ohio-100, Kansas-50 and Arkansas-50 finished (exit 0, uploaded); South Dakota-100 was still RUNNING. Motion texts are State Specific Handling's (`457fefb`: its Ohio v110-100 read can run now, the sample has uploaded); this note asks for the gate read only.

## What I need from you
1. **Gate-by-gate read A to J** (PASS, WARN, FAIL, SKIP, one-line reason for each non-PASS) of `report.md` and `result.json`, with the sample header line (`sample: N bill(s) and M vote event(s)`), `session` / `active_sessions`, GET count and run time, task-definition revision, any `No date found` or vote-page warning lines, any error or block signature, and for vote events: 3 events' counts, named-voter counts (must be equal) and 3 names, how many events have counts not equal to named voters, how many are counts only:

| State | Prefix | Size | Say also |
|---|---|---|---|
| Ohio (OPEN-992) | `dev-probe-oh-20261201-v110-100` | 100 bills, 300 objects | run time (about 8 minutes by task state); vote events with named voters; unmatched voter names (e.g. Piccolantonio) |
| Kansas (OPEN-974) | `dev-probe-ks-20261201-v110-50` | 50 bills, 500 objects | votes now present? (the 10-bill sample had 0); is the "No date found for action row Hearing" count still 18-ish or higher |
| South Dakota (OPEN-987) | `dev-probe-sd-20261201-v110-100` | 100 bills, 500 objects | named voters equal counts across the larger sample |
| Arkansas (OPEN-1022) | `dev-probe-ar-20261201-v110-50` | 50 bills, 500 objects | votes now present? (the 10-bill sample had 0); gate I WARN reason |

2. **South Carolina failing URL (OPEN-1146):** from the log of `dev-probe-sc-20261201-v110-vr` (30 bills, 300 objects; RED, IndexError in `scrape_details`, `sc/bills.py:416`): the failing bill's **detail-page URL** (from the traceback or the last request before it). That probe was launched WITHOUT `--record-responses`, so the page bytes were most likely not saved: say whether they were (a saved file for that URL) or not. URLs and names only. No sc.gov request by you; a one-URL save will need Ramon's own word, via the Project Manager.
3. **South Carolina votes, meanwhile:** from the earlier South Carolina probe samples with votes (v107, prefix `dev-probe-sc-20261130`; 2 vote events) say the vote events' counts, named voters and motion texts if the sample is still there. If gone, say so.
4. Nothing else. No retry, no other prefix.

## Not authorized
Any launch, load, scrape, build, registration, rollback or write by you (other than your reply note); any other prefix or state; any value or secret in a reply; document bodies.

## What I did not verify
Anything beyond task states; what the reports say; that the uploads are complete (exit 0 with "finished, uploaded" is what the Mac read).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
