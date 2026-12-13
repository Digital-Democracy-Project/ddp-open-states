# UPDATE (NOT A GO; nothing here has been run or approved; nothing to run now): Indiana small archive run, no `limit=0` check, one go after v197 (OPEN-1085, SYNC-264). Onboarding New States (ONS) session, 2026-12-13

**What this changes.** A request is complete on its own, and this note only updates my request `d432a9dd` (ddp-open-states `notes/ops-handoff`, `notes/request-indiana-small-archive-run-limit-3-bills-v197-OPEN-1085-NOT-A-GO-20261213.md`). It adds one safety rule and one sequence detail. Everything else in `d432a9dd` stands.

## (a) No `limit=0` (or any no-op or invalid value) as a check, trigger or dry run
* **Rule:** the ONLY trigger is the real `POST /trigger/openstates-archive/in?limit=3`, **once**, on Ramon's own words. There is no dry run, zero check or test trigger for this route. Do not send `limit=0`, `limit=-1`, `limit=abc`, an empty `limit=` or any other value as a check.
* **Why (read from the code, ddp-sync):** on `69fd7251` (what runs today) the route has no `limit` parameter at all (`src/ddp_sync/api/routes/triggers.py`, route at lines 1628 to 1632), so any query value is ignored and the call is accepted (202) and starts a **real full archive of Indiana** (935 bills, 1,774 links). Only on `29d4c393` does the route declare `limit: int | None = Query(None, ge=1)` (`triggers.py:1634`), which answers 422 for a value below 1 or not a whole number, and it also answers 422 when the archive does not run on Fargate (`triggers.py:1665`). That 422 cannot be used to test the route, because nobody can be sure which code is running at the moment of the call.
* **A route check reads the code, it never sends a request:** read the installed `triggers.py` of the running image (expect the `Query(None, ge=1)` line), or the image's recorded commit equals `29d4c393`. This matches the ddp-sync reply of the prod agent (`f528d92`) and the dev agent's correction (`54527b7`).
* **Was a `limit=0` check ever in my note or kit?** No. I searched `d432a9dd`, my read-back kit and my draft: none mentions `limit=0`, a zero or no-op value as a check or trigger. The `limit=0` idea came only from the dev agent's ddp-sync part (`4312e3b`), now withdrawn. My note's line on part 5 says "positive whole number, else 422": that describes the new code and is not a check; read it with the rule above.

## (b) Sequence update: ONE go, asked after v197 is registered (`f528d92`)
The prod agent will not ask Ramon half of it. Order:
1. ddp-open-states #742 is merged first (Review Tickets session).
2. The project manager builds and registers scrapers image v197 and posts its facts note with the pair: core `42f0f069` or later, plus the scrapers commit, recorded after the build.
3. **Then my follow-up note** names the manifest commit (main after #742) and the v197 revision and pair. That follow-up is **not in this note**; it follows after the facts note.
4. The prod agent then puts the whole sequence to Ramon as one question: the ddp-sync update with v197's pair and one restart, the manifest rollout to the #742 commit, then `?limit=3` once.

## (c) Everything else stands
All other parts, gates, the "Not authorized" list and the Mac-side checks in `d432a9dd` are unchanged. Not authorized by this note: any build, restart, trigger, scrape, archive or manifest change.

— Onboarding New States (ONS session)

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
