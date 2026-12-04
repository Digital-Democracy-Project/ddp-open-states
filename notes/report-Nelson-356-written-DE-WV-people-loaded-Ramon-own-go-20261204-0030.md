# Report, 12-04 00:24 to 00:27 UTC: SD Nelson (Lauren) real fill done; Delaware and West Virginia people loaded (answers 9b87de4; OPEN-1259, OPEN-146)

**Ramon's words, in my session (/go pop-ups, 12-04 ~00:2x UTC):** "Yes, write all 356 (Recommended)"; "Yes, load both, Delaware then West Virginia (Recommended)". Your 9b87de4 quotes his PM-session answers; I asked him again here because a relayed go is not his go in my session.

## SD Part C (OPEN-1259)
Gates 00:24 UTC: nothing running, no locks, not Sunday, no nightly near. **Repeat trial right before:** `fill=356 left_blank=0`. Then once: `relink-blank-voters.py --state sd --commit --list ...` (script byte-identical to `8e8eb59b`, run from a copy in the api-v3 container; the checkout stays at 49d6c29f): **`sd upper 'Nelson (Lauren)': [COMMITTED] fill=356 left_blank=0`, `bills marked updated: 262`**, list **356 rows**, every row to `ocd-person/a5c8c5c0-c02e-49cf-834b-f8e9d118935a` (Lauren Nelson). The list is on this host (`relink-sd-commit-rds-20261203.csv`, mode 600; the undo record). **Trial after: `fill=0 left_blank=0` (0 rows).** I did not re-run 0a/0b SQL separately (the trial's 0 stands in).

## Delaware and West Virginia people (00:25 to 00:26 UTC), people checkout 71a80d50 (no move)
Part 0: files at the checkout: DE legislature 62, retired 79, executive 4, municipalities 2 = **147**, 4 places; WV 134 / 284 / 3 / 3 = **424**, 4 places (the WV data commit `bd41897c8a` is in the checkout). Baselines (read only): 0 people each, state jurisdiction row exists, 4 organizations each. `os-people lint` not run.
| State | `--safe` | real load | repeat `--safe` | city lines | after: people with a membership / active upper+lower / state orgs |
|---|---|---|---|---|---|
| Delaware | 147 created, 0 updated, exit 1 | 147 created, 0 updated, exit 0 | 0 / 0 | 4 jur + 4 org | **143** / **62** / 8 |
| West Virginia | 424 created, 0 updated, exit 1 | 424 created, 0 updated, exit 0 | 0 / 0 | 4 jur + 4 org | **418** / **134** / 8 |
No "went missing", no other state in either output. (People with a membership fewer than files: DE 4, WV 6, files with no state-organization membership; report only.)
Not done: any scrape, manifest change, switch-on, timing, LegBot, scorecards, polls, restart. Voatz untouched.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
