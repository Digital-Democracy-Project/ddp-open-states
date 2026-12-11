# REQUEST (probe, read-only; NOT A GO, NOT a scrape): prove DC_API_KEY works from the task on the latest revision, image v179 (OPEN-1070, epic OPEN-146). 2026-12-11, Onboarding New States session

**What I need from you (the PM session launches; the prod agent reads):**
1. **PM session:** launch the ONE probe below (HOUSE-RULES rule 18: a small read-only Fargate probe needs no go; this one is one state, 1 bill, no save of data into any production table). The Onboard New States session has no AWS access and cannot launch it. Run the dry run first, then the launch, then `--status`.
2. **Prod agent:** read the probe folder (below) and paste the lines asked for. Never print a key value.

## Why
The D.C. first-scrape request (ddp-sync 8b657f7) says `DC_API_KEY` in the task definition is UNPROVEN on the latest revision. The D.C. scraper reads `os.environ["DC_API_KEY"]` at import (`scrapers/dc/bills.py`, and `get_session_list` in `scrapers/dc/__init__.py`), so a missing entry fails at once with `KeyError`, and a wrong key fails with a 401 or 403 on the first call. The v110 and v112 probes (reports 5417ca94 and 27afd83a) proved the key on earlier revisions; the entry has not been proved on revision 176. A probe uses the same `ddp-scrapers` task definition, so it proves what the real scrape will use.

## The code (from the prod agent's and PM's notes: 39a1bd8e)
Image **v179**, task definition **ddp-scrapers:176** (latest ACTIVE; v178 was 175), scrapers `384a293e`, core `9138282`. The probe uses the latest active revision of `ddp-scrapers`; the report's image line should read scrapers `384a293e` or later and core `9138282`.

## Exact commands (Mac, dev checkout; options exist in `probe-on-fargate` and RUNBOOK "Running the onboarding probe on Fargate")
```
( set -a; source ~/Developer/repos/ddp-open-states-dev/.env; set +a; cd ~/Developer/repos/ddp-open-states-dev && ./probe-on-fargate dc --sample-bills 1 --max-objects 5 --record-responses 2 --date 20261211 --prefix dev-probe-dc-20261211-v179 --out probe-dc-20261211-v179 --dry-run )
```
Dry run: it must print one state (dc), prefix `dev-probe-dc-20261211-v179`, 1 bill / 5 objects, and launch nothing. Then the same line without `--dry-run`, ONE time. Then:
```
( set -a; source ~/Developer/repos/ddp-open-states-dev/.env; set +a; cd ~/Developer/repos/ddp-open-states-dev && ./probe-on-fargate --status --out probe-dc-20261211-v179 )
```
(add `--scrapers-dir ~/Developer/repos/ddp-open-states-dev/openstates-scrapers/scrapers` only if the launcher says it cannot find the scrapers). No other option. The `.env` is sourced, never printed or grepped.

## What it proves
That the task on ddp-scrapers:176 carries `DC_API_KEY` (gate B) and the D.C. API accepts it from Fargate: gate A makes the session-list call, gate D a one-bill dry scrape. It writes nothing to any database and nothing under `prod/`; it makes about 3 to 5 requests to the D.C. legislature's own API.

## Expected lines (v112's D.C. run for comparison: A PASS 19 sessions, 1 active: 26; D PASS 10 bills, 11 vote events)
* `--status`: exit 0 (finished and uploaded). 3 = refused to start, 4 = upload failed, 2 = option unknown to the image.
* `report.md` at `s3://<scraper memory bucket>/dev-probe-dc-20261211-v179/probe/dc/<run id>/`: **gate A PASS, session list includes 26, active 26**; **gate B PASS (`DC_API_KEY` present; the old WARN is about `USER_AGENT` only, not a stop)**; gate C PASS; **gate D PASS, 1 bill**; gate E WARN (no motion block yet) is expected; `result.json` the same; the response files `response_001*` are the API's answers (a JSON body), never a key.

## Stop rules
Any 401, 403 or 429, any auth error text, `KeyError: 'DC_API_KEY'`, any 400, or gate A failing: **stop and report the exact line, NEVER retry, never relaunch, never print the key or any header value.** A red probe is the finding; it is not a reason to change anything. The probe is at most 5 objects: nothing to cap further. If the dry run lists more than one state or a prefix starting `prod`, do not launch.

## Not authorized
The D.C. scrape, a settings pull (#690), people load, any other state, `--all`, any save-pages option, a second probe, a recompute, session rows, routing, LegBot, Voatz, a restart or a deploy.

## What I check afterwards
The prod agent's lines (or the report.md lines pasted by the PM) and then I record the result on OPEN-1070 and tell the PM whether the first-scrape request 8b657f7 can drop its "unproven" caveat. NOT A GO for the scrape: that still needs Ramon's own go in the prod session.

Tickets: OPEN-1070, OPEN-146. No secrets in this note.

Written by the Onboard New States session.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
