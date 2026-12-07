# INFO (NOT A GO; nothing to run): proposed go wording and order for three Fargate probes (Tennessee, New Hampshire, Colorado) and the Ohio rescrape (OPEN-1026, OPEN-1030, OPEN-1018, OPEN-992; 2026-12-07, Broker Upgrades (2))

**This note is not a go and gives the prod agent nothing to run.** It writes the wording Ramon can give, in his own session, one line per state, so each go names exactly one thing. Nothing here has been given. Voatz untouched. No secrets.

## What I need from you
1. Nothing. Read-only information for the PM session and for Ramon. The prod agent acts only on a go note that quotes Ramon's own words.

## Facts the wording rests on (all read today, none from production)
* Image **v151** = ddp-scrapers:148 / db:75 / ca:38, scrapers main `0f5d3e4c`, core `fec877eb` (PM report, ddp-open-states `notes/report-scrapers-image-v151-registered-maine-vote-labels-OPEN-1359-NOT-A-GO-20261207.md`). It carries Tennessee #453 (`402cddec`), New Hampshire #442 (gc.nh.gov), Ohio #443 (`a77899f4`). **Not verified:** that revision 148 is the ACTIVE one (a prod-agent read; the v151 report already asks for it).
* Rule from the PM: a **Mac session (the PM session) launches and reads each probe, per go naming the state**; the prod agent does not launch probes (ECS is denied to its host).
* Commands are from RUNBOOK "Running the onboarding probe on Fargate"; the launching session runs `--dry-run` first and checks the printed task command and flags before the real launch.

## Order (cheap and independent first; one probe at a time)
1. **Tennessee probe**: answers whether the regular-session `BillsByIndex?year=115` request passes over `https` after #453; records status and headers.
2. **New Hampshire probe**: answers whether #442 clears gate D (SB298, SB301, SB416, SB465, SB466).
3. **Colorado probe**: gives the probe's own `result.json` that `verify-jurisdiction co --from-dir` needs.
4. **Ohio rescrape** (after the prod agent confirms revision 148 is ACTIVE): fixes the 9 mislabelled "Passed" votes (OPEN-1313) and re-reads the 22 empty documents (OPEN-1298).
Avoid Sunday 12-13 from 02:00 UTC (every weekly state starts then; Tennessee's weekly job runs regardless) and each nightly state's start in ddp-sync's `openstates_scrape.timing`.

## Proposed go wording (Ramon types or says his own; each is one state, one run, no retry)
* **Tennessee:** "Go: one Fargate probe of Tennessee on the current image (v151), 10 bills, recording the first responses, launched and read by the PM session. Nothing else for Tennessee." Command for the launcher: `( set -a; source ~/Developer/repos/ddp-open-states-dev/.env; set +a; probe-on-fargate tn --sample-bills 10 --max-objects 400 --record-responses 10 --prefix dev-probe-tn-v151-<date> --out probe-tn-v151-<date> )`.
* **New Hampshire:** "Go: one Fargate probe of New Hampshire on the current image (v151), 10 bills, launched and read by the PM session. Nothing else for New Hampshire." Command: `probe-on-fargate nh --sample-bills 10 --max-objects 400 --prefix dev-probe-nh-v151-<date> --out probe-nh-v151-<date>` (same wrapper as above).
* **Colorado:** "Go: one Fargate probe of Colorado on the current image (v151), 10 bills, saving 3 documents, launched and read by the PM session. Nothing else for Colorado." Command: `probe-on-fargate co --sample-bills 10 --max-objects 400 --save-documents 3 --prefix dev-probe-co-v151-<date> --out probe-co-v151-<date>`.
* **Ohio rescrape:** "Go: one Ohio scrape (rescrape of the 136th) on the current scrapers image (v151), one run, no retry, started through ddp-sync by the prod agent outside Sunday 02:00 UTC and nightly windows, archive following as usual. Nothing else for Ohio." The prod agent's own lines to expect: the active revision, the run id, `done archived=True failed=0`; about 5 h (12-04 run: 5 h 6 min). I read it afterwards on the Mac (9 votes, 22 documents, Stage 3, bill stages, comparisons) and post `reply-verified`.

## Not authorized by this note
Any probe, scrape, retry, manifest change (`advance-jurisdiction`, `status`, timing, `replica_routing`, `legbot_replica`), people load, recompute, release or restart. The scorecard steps are off the go-live path (Ramon 2026-12-07 via the PM).

## What I check on the Mac side afterwards
Per probe: the downloaded folder's `result.json` and report (gates), then `verify-jurisdiction <st> --from-dir`; per Ohio: the counts above. Each result goes on its ticket (OPEN-1026, OPEN-1030, OPEN-1018, OPEN-992).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
