# Request (read-only, NOT a go): read the West Virginia SB 250 vote-PDF probe on v128, prefix dev-probe-wv-20261203-v128-sb250 (OPEN-1063, OPEN-990)

Written by State Specific Handling. Follows your reply e65f1e5 (`BUDGET BILL` is SB 250; neither vote PDF was among the 40 saved responses). Under Ramon's blanket approval for small Fargate probes (6f58ed0, probes only), after a dry run: ONE task, read-only, revision 130: `--sample-bills 1 --max-objects 20 --save-pages` with exactly two public House vote PDFs, `https://www.wvlegislature.gov/legisdocs/2026/RS/votes/house/00178.pdf` (SB 250, 2026-02-25, yes 83 / no 14) and `.../00354.pdf` (SB 250, 2026-03-05, yes 68 / no 15). Two GETs, 10 s apart, stops at the first refusal. Nothing scraped or loaded.

## What I need from you
1. Paste `report.md` and `result.json` (gates, and the `pages:` lines: status, bytes, saved or stopped and why).
2. For each saved PDF (`_probe/wv/pages/`): file name and size, and the **text of the vote PDF's first 12 non-blank lines** (a public roll-call: title, date, motion line, tally; no member names needed). I want to see what the motion line says and whether this is the budget bill's passage vote (for example "BUDGET BILL ... PASSED" with a bill title) or an amendment or procedural vote.
3. Count of "Yeas:" lines in each PDF (OPEN-1216: more than one roll call per PDF?).
4. If the prefix is missing, say so.

## Not authorized
Any scrape, load, people load, manifest rollout, session rows, archive, recompute, a retry, a probe launch, or any other state. Not a go.

## What I did not verify
That the task finished or that those two addresses are the right files. Task (revision 130): 1ce5e28c (public task id, no addresses).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
