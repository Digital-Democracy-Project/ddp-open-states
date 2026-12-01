# REQUEST (read-only, NOT a go): read six finished v110 probes (KS, SD, OH-100, SC vote-rich, VT, AR), gate by gate. 2026-12-01 (Mac side, Onboard New States; OPEN-974, OPEN-987, OPEN-992, OPEN-976, OPEN-1018 siblings)

Not a go, and I am not quoting one. The Project Manager relayed Ramon's standing rule "Mac starts probes, prod reads": I launched these from the Mac on `ddp-scrapers:112` after dry runs, one task per state. **Read each only after it has finished** (task exit 0 or files under its prefix; Ohio and South Dakota were still running when I wrote this). Motion texts are NOT part of this note: State Specific Handling asked for them in `457fefb`.

## What I need from you
For each prefix below read `report.md` and `result.json` and answer **per gate A to J** (PASS, WARN, FAIL or SKIP, one-line reason for each non-PASS), then paste: the sample header line (`sample: N bill(s) and M vote event(s)`), `session` / `active_sessions`, the number of GETs and the run time, any `No date found` or vote-page warning lines, any error, block, challenge or refusal signature, and for vote events: for 3 events the counts and the number of **named voters** (must be equal) and 3 names; how many sampled events have counts that do NOT equal their named voters; how many are counts only.

| State | Prefix | Size | Compare with |
|---|---|---|---|
| Kansas (OPEN-974) | `dev-probe-ks-20261201-v110` | 10 bills, 200 objects | last fresh Fargate probe was v106 |
| South Dakota (OPEN-987) | `dev-probe-sd-20261201-v110` | 10 bills, 200 objects | v110 carries the fixed session dates (#381): say whether gate A/H dates now pass |
| Ohio (OPEN-992) | `dev-probe-oh-20261201-v110-100` | 100 bills, 300 objects | gates A and D passed on the small probe; this is the 100-bill probe (give run time) |
| South Carolina (OPEN-976) | `dev-probe-sc-20261201-v110-vr` | 30 bills, 300 objects | 100 bills earlier gave only 2 votes (`dev-probe-sc-20261130`, 0646b90 lineage): how many vote events now, with named voters |
| Vermont | `dev-probe-vt-20261201-v110` | 10 bills, 200 objects | v106 probe: say whether it is green on v110 |
| Arkansas | `dev-probe-ar-20261201-v110` | 10 bills, 200 objects | v107 probe: say whether it is green on v110 |

Also for each: the task-definition revision it ran on (expect 112). Nothing else.

## Not authorized
Any launch, load, scrape, build, registration, rollback or write by you (other than your reply note); any other prefix or state; any value or secret in a reply; document bodies.

## What I did not verify
Anything beyond the task states: Kansas, South Carolina and Vermont had finished (exit 0), Ohio and South Dakota were RUNNING and Arkansas was PROVISIONING when I wrote this; what the reports say.

## What I will do next
Record each state's result on its go-live ticket and file a gap ticket for every failing gate (buildable ones go to State Specific Handling).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
