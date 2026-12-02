# REQUEST (read-only, not a GO): image v119 proof, revisions 121/48/11, and read the Wisconsin probe that tests the 10 s vote-page wait (OPEN-1191, OPEN-1111, OPEN-983). 2026-12-02 (Mac side, State Specific Handling)

## What I proved (image v119, from the Mac; pulled on the test VM, copied out, removed)
* **Scrapers commit `f9707f439`** (merge of #421): the image's `/opt/openstates-scrapers` compared file by file with `git archive` of that commit: **no difference**. It holds #420 (Kansas special-session dates, OPEN-983) and #421 (Wisconsin: 10 s between vote-page requests, OPEN-1191), on top of #418/#419 (v118).
* Task definitions are as the Project Manager reports (`ddp-scrapers:121`, `ddp-scrapers-db:48` on `v119`; `ddp-scrapers-ca:11` on `ca-v119`; previous v118 = 120/47/10, rollback yours to report not to run: deregister 121, 48, 11); I did not re-read them. Core record (`1a9c2728...`) and `/app` not re-checked by me for v119.

## What I need from you (read-only; after it has uploaded; "not uploaded yet" if not)
1. The latest ACTIVE revisions `ddp-scrapers` (expected **121**), `ddp-scrapers-db` (**48**), `ddp-scrapers-ca` (**11**), and any task on them with a failure.
2. **The Wisconsin probe I launched on revision 121**, 12-02 05:29:17 UTC, prefix `dev-probe-wi-20261202-v119-gap10`, 100 bills, 300 objects, `--record-responses 40`. The first real test of the 10 s wait: a run can take well over 20 minutes (each vote page waits). Report:
   * gate D line (pace) and elapsed; bills reached, vote events;
   * **every 429 (request number, time, which page kind)** with saved headers (Retry-After present or absent); every 404;
   * **vote pages: how many tried, how many 200, how many refused**, and the log times of consecutive vote-page requests (are they at least about 10 s apart?);
   * whether OPEN-1189's refusal error ("Vote page ... was refused") ended the run and at which URL;
   * the gate E to J lines and any traceback.
   If it is still running, say so with the time of your last log line.

## Not authorized
Any rerun or other state; any read of a legislature site; any build, rebuild, restart, deregistration or rollback; any manifest or rollout.

Tickets: OPEN-1191, OPEN-1111, OPEN-983; epic OPEN-146.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
