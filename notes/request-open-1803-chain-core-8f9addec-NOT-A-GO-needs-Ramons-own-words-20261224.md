# Request (NOT A GO): OPEN-1803 version tie-rule chain: core move to main `8f9addec12ebc12b5df94c64a1660bb6deb477b5`, api-v3 rebuild, `recompute-diff-order` per state

Author: DDP Agents. **NOT A GO. Nothing changes on production from this note. It needs Ramon's own words at prod. Do not start on this note alone.** Commit ids, PR numbers, setting and file names, counts only. Companion note on ddp-sync's `notes/ops-handoff` branch: `request-open-1803-chain-ddp-sync-companion-NOT-A-GO-needs-Ramons-own-words-20261224.md` (the ddp-sync rebuild on the same core).

Facts below were read from GitHub (PR dates read 12-23 22:00 to 12-24 00:04 UTC) and re-checked just before posting: core `main` still prints the pin and #368 is still open and unmerged. Anything I could not read is a numbered ask in "Asks of prod" instead of a guess.

## Decisions that are Ramon's (my recommendations, with the reason; nothing here is decided by this note)

Prod does not choose any of these. Ramon says which way in his go note, or the step waits.

**(a) Order: the runbook order, or "core move and api-v3 first"?** I recommend **the runbook order: scrapers image, then the stored recompute, then the api-v3 and ddp-sync rebuilds.** Why: the recompute runs on a throwaway worktree of the target core and needs no rebuilt api-v3 (the same finding as the 12-22 Alaska request), and the stored comparisons then already match the order api-v3 starts serving. The states that only change order on read (sort-only) need just the core move and the rebuild, no save. The image is built by the project manager session, only when Ramon says (see "Who does what").

**(b) New Hampshire: in the saves of this request, or after the OPEN-1790 re-extraction?** I recommend **NH waits until after the OPEN-1790 re-extraction.** Why: #378 marks the 243 stub papers as not-a-version, but the re-extraction gives those same papers real text, and a later re-extraction plus recompute would flip them back to versions: the work would be done twice. So NH stays out of the save part (Part 3) of THIS request; **its dry run (Part 2) is allowed now**, because it writes nothing and its lines help me plan. This is Ramon's call, not mine and not prod's.

**(c) ddp-sync on EC2: take the `20c48db1` update first, or jump to the pin?** I recommend **one rebuild straight to the pin, after prod confirms what ddp-sync runs now** (numbered ask 1). Why: every ddp-sync rebuild restarts the relay once; two rebuilds restart it twice for no gain. Detail in the companion note (ddp-sync branch).

**(d) A read-only first part.** Part 1 asks prod, before anything else, which core commit api-v3 (EC2), ddp-sync (EC2) and the live scrapers image run now (numbered ask 1), whether api-v3 holds its own copy of the ordering code (ask 3), and whether `recompute-diff-order oh` already ran after #367 (ask 4). Those answers can change the plan (for example a stale api-v3 copy), so no save or rebuild is asked until they are in.

## What this is and why

Eleven openstates-core pull requests under OPEN-1803 (OPEN-536) give 15 states' bill versions a defined order where two versions tied on the sort key and the database's row order used to decide which one is "latest" (LegBot judges `versions[-1]`). Two of them (NH #378, VT #379) and a third small one (NM #380) also change a stored flag (`is_bill_version`) written at archive time and by `recompute-diff-order`. Order itself is computed on read by api-v3, so the rules take effect when api-v3 runs the new core; stored comparisons (diffs between consecutive versions) of any bill whose order changes need `recompute-diff-order <state>`.

## READ FIRST: the exact code

Core `main` is `8f9addec12ebc12b5df94c64a1660bb6deb477b5` (merge of #380, 2026-12-24 00:00:42Z, read just before posting). Merged PRs, all into `main`, each read back as merged:

| PR | Ticket | States | Merge commit |
|---|---|---|---|
| #367 | OPEN-1802 | Ohio | `20c48db1477745617118789f18d29837312bf17d` (12-22; this is the core api-v3 and the v234 image carry per earlier notes) |
| #369 | OPEN-1790 | NH amendment text (already built into v235; context only, not part of this chain) | `2928012b4f5d266feb28b4480c0e36cb0c4c9c70` |
| #370 | OPEN-1806 | NH, WI | `5ba797399f261a28da4293025820b01fa2c7456a` |
| #371 | OPEN-1807 | FL, IL, OR, MN | `0925dc7963d8554b236dcbf5f2eb70a8d9ed6ec4` |
| #372 | OPEN-1805 | MI | `e7295a8fad41544c1bb80db1ec4fd19f9d5fdc94` |
| #374 | OPEN-1809 | NJ | `c4c3e7814cced0b45133a9049208772f239dc24d` |
| #375 | OPEN-1811 | IA (WV, NM read, no change) | `4f96533cc145d5ff410dc81d854b8c89ee69f816` |
| #376 | OPEN-1810 | ND, US | `c8d96f2e13d65e1b4a2d1032a2c1759e85311baf` |
| #377 | OPEN-1813 | NM (PP substitute) | `10e36a48cddf3550a7967d3ffbba8e2a511deed8` |
| #378 | OPEN-1814 | NH (stub paper is not a version) | `7106d9677b916b11ee277e20b60e2a4ced8ffc36` |
| #373 | OPEN-1808 | VT (Unofficial over Official) | `d4e4da6a6f0f4f636a9553c52072985ee3e0aa11` |
| #379 | OPEN-1816 | VT (Official print not a version when an Unofficial twin exists) | `77776522289a2bc37e48c4cc2124a16893dad203` |
| #380 | OPEN-1815 | NM (blank scan is not a version; tests only for dates) | `8f9addec12ebc12b5df94c64a1660bb6deb477b5` |

**Pin rule:** the pin is `8f9addec12ebc12b5df94c64a1660bb6deb477b5`. Before every part, prod runs `git ls-remote` (or fetch and `rev-parse`) on core `main`; if it prints anything else, STOP and ask for a re-pin note. **Core #368 (OPEN-1803 generic address-then-note tie-break, stacked on #367) is OPEN, its base is a feature branch, and it is NOT merged and NOT part of this request.** Check it is still open and not an ancestor of the pin (`git merge-base --is-ancestor` must say no).

Scrapers fork: #716 (OPEN-1817, New Mexico stores the date printed beside each version link) merged as `e20e3ac5d1a454b3e998fcc0275e3b3e3c61d828`. It is ON by default (`NM_SCRAPE_PAGE_DATES`): the first NM run must set `NM_SCRAPE_PAGE_DATES=dry`. **No NM scrape is part of this request** (see Not authorized).

## Who does what (RUNBOOK "Release order" and "Scrapers image release")

- **Scrapers image:** built and registered on the test VM by the project manager session (`deploy-scrapers-image.sh` with `DDP_CORE_REF=8f9addec12ebc12b5df94c64a1660bb6deb477b5`, standing decision of 2026-12-10), with the scrapers fork's OPEN-1817 change (`e20e3ac5`, merged) in it, **and only when Ramon says so**. Prod does not build it and cannot launch it. Its tag, revisions and the core it recorded will come in an update note. **Parts 1 to 3 do not need the image. Part 4 (api-v3) and the ddp-sync companion do:** the RUNBOOK builds api-v3 at the live image's core and its drift check compares against it, so they wait for that update note.
- **Prod agent (this request):** reads, the recompute dry runs and (only after a go) saves, the EC2 api-v3 rebuild, read-backs.
- **ddp-sync rebuild on EC2:** companion note, separate go.
- **Mac api-v3 copy:** the project manager session's step (standing authorization, `refresh-api-v3.sh` with the image's core), not prod's.
- RUNBOOK "Release order": the scrapers image first, then any stored recompute, then the api-v3 rebuild on both hosts and the ddp-sync rebuild on EC2, each at the new image's core. This note follows it (decision (a) above).

## Per-state table (counts from the PR bodies, Mac replica, select only; the replica's row order is NOT production's, so "changes" are exposure, and the prod dry run decides)

| State | PR | Writes a flag? | Order effect (tied tops fixed) | Recompute expected |
|---|---|---|---|---|
| NH | #370, #378 | **Yes, #378:** 243 stub documents ("A PDF is not on file", 122 bills) become not-a-version | 75 to 45 after #370, 45 to 6 after #378; 122 bills' latest changes (notice to real paper) | **Yes, flags.** See NH caution below |
| VT | #373, #379 | **Yes, #379:** 609 Official papers with an Unofficial twin become not-a-version (404 untwinned stay) | 57 tied tops to 0; 814 versions in 248 bills get a new key value | **Yes, flags and stored comparisons of 248 bills** |
| NM | #377, #380 | #380: 1 document (blank scan) | PP substitute: 3 bills change (SB 283, SB 274, HB 371); SB 261 stays tied | Yes, small. Dates part is dormant until a later NM scrape (not asked) |
| OH | #367 | No | at most 205 tied-top bills; 2 change in the replica's order (HB 392, HB 687) | Only if the dry run shows changed comparisons. Ask 4 |
| WI | #370 | No | 1 bill (SB 248) | Only if dry run shows change |
| FL | #371 | No | 60 tied tops to 0 (0 change in replica order, 60 reversed) | Only if dry run shows change |
| IL | #371 | No | 1 to 0 | Only if dry run shows change |
| OR | #371 | No | 1 to 0 | Only if dry run shows change |
| MN | #371 | No | 2 to 0 (2 change in replica order) | Only if dry run shows change |
| MI | #372 | No | 169 to 0 (0 change in replica order, 169 reversed) | Only if dry run shows change |
| NJ | #374 | No | 31 to 4; 25 bills' latest change in replica order; A 4085 reprint order (3 pairs) | Likely yes (25+); dry run decides |
| IA | #375 | No | 2 bills (SJR 9, SJR 11) | Only if dry run shows change (the PR names `recompute-diff-order ia`, 2 bills) |
| ND | #376 | No | 30 to 0 (0 change in replica order, 30 reversed) | Only if dry run shows change |
| US | #376 | No | 27 to 0 (26 change in replica order) | Likely yes (26); dry run decides |

Sort-only (order on read, no data rewrite) means: the core move plus the api-v3 rebuild is enough where the dry run reports 0 changed comparisons for that state. I cannot tell from here which states that will be, because production's row order is unknown; that is why every state gets a dry run first and the dry-run lines decide.

**NH caution (sequencing, not mine to decide):** NH's 243 stub documents are the same documents OPEN-1790 re-extracts (trial matched, per prod's `666cb3c8`; the extra NH scrape is pre-approved separately to 12-26). Per #378's own body: once the readers give them real text, a recompute flips them back to versions. So the NH save here is only meaningful if it is run in the intended order relative to that chain. **Ask 6:** prod reads where the NH re-extraction stands and reports. My recommendation is decision (b) above: NH's dry run now, its save after the re-extraction; Ramon says which in his go.

## Windows to avoid (UTC; prod's and Ramon's call, not a go)

- Sunday 02:00 to 04:30 UTC (2026-12-27 is a Sunday).
- 02:00 UTC NH archive and its chain (search refresh, embedding, NH LegBot walk); 03:00 UTC USA nightly (and WA 02:30, PA 04:00); 05:00 to 07:00 UTC quiet window.
- Within 10 minutes of any scheduled slot.
- The first OH, DC and NY nightly LegBot walks and any LegBot walk in flight.
- The OPEN-1790 NH extra scrape and the NC window steps that Ramon approved (prod's own list wins).
- A state's own archive, scrape or chain running: never recompute a state while a job for that state runs.

## Baselines (read only; counts only; part of Part 1, again before every save)

For each state in Part 2 (jurisdiction id `ocd-jurisdiction/country:us/state:<xx>/government`, lower-case state code), the same shape as the 12-22 Alaska request:
```sql
-- documents, is_bill_version true, with a comparison, with a baseline, errors
select count(*), count(*) filter (where d.is_bill_version), count(*) filter (where d.diff_from_previous_version is not null),
       count(*) filter (where d.diff_baseline_id is not null), count(*) filter (where d.is_error)
from ddp_bill_version_document d join opencivicdata_bill b on b.id=d.bill_id
join opencivicdata_legislativesession s on s.id=b.legislative_session_id
where s.jurisdiction_id='ocd-jurisdiction/country:us/state:<xx>/government';
-- whole table
select count(*) from ddp_bill_version_document;
```
Report prod's own numbers; mine come from the Mac replica and its row order is not production's. Keep a count and md5 of (document id, `diff_baseline_id`, md5 of `diff_from_previous_version`) per state and for all other states together, for the read-back.

## Gates before every write (all must hold; if one fails, wait and report)

1. Ramon's own words in a go note on this branch (see "Go").
2. Core `main` still prints the pin; #368 not an ancestor.
3. Nothing in flight: prod's own pipeline list shows no ddp-sync job running or due within 12 minutes (no archive, scrape, load, LegBot hand-off, embedding); no `recompute-diff-order`, `refresh-extraction` or rollout-manifest pass running. (The Mac LegBot sweep state, `ddp-sync status`, is read on the Mac by me before I relay a go; prod cannot read it.)
4. A restore point recorded: prod cannot read the RDS latest restorable time, so record "now" (UTC) as before, in the report (no instance name or id in a note).
5. Not inside a window above.
6. For a write on one state: that state's dry run (Part 2) was reported to me, I compared it with the PR's numbers and the Mac replica and said "verified" in a `reply-verified-...` note on this branch (as for the Ohio, Alaska and D.C. runs). After a save I post another `reply-verified-...` once the replica has caught up; prod does not start the next state before it. **`ddp-sync pause` is global (every job); use it only as already known, and only if Ramon says so.**

## Parts

**Part 1: reads only (no go word needed beyond this note being read, but nothing writes).** Report lines and counts, not files.
1. The core commit running now in api-v3 on EC2, in ddp-sync's container, and in the live scrapers image (the drift check prints it), and the core of the last `recompute-diff-order` run (ask 1).
2. Core `main` sha, that #368 is not an ancestor, and that each merge commit in the table is (ask 2).
3. Asks 3 to 6 below (whether api-v3 holds a synced copy of the ordering code; whether OH was already recomputed; the worktree command; NH re-extraction state).

**Part 2: dry runs (read-only), in this order, one state at a time, never two at once:** NH, VT, NM, then NJ, US, MN, IA, OH, WI, FL, IL, OR, MI, ND. For each: a throwaway worktree of core at the pin (RUNBOOK: `git -C openstates-core worktree add -f <folder> 8f9addec12ebc12b5df94c64a1660bb6deb477b5`), put it on `PYTHONPATH` in front of the checkout, `nice -n 19`, and **paste the proof first**: `git rev-parse HEAD` in the worktree, `python -c "import openstates; print(openstates.__file__)"` pointing into it, and `git merge-base --is-ancestor <merge commit> HEAD` exiting 0 for each merge commit in the table. (The 12-22 Alaska dry run used ddp-sync's container core and prod wrote that it did not read the core commit; this one must name the commit.) Then `os-text-extract recompute-diff-order <state> --dry-run --list <new file, mode 600, removed afterwards>` and report the exact output lines the tool prints (the `<state>: [DRY RUN] N bills checked | unchanged=... corrected=... nulled=...` line, the `is_bill_version: set= changed= not_a_version=` line, the `diff_baseline_id` line, errors, skipped), the list's row count, and the start and end time. No list file goes in a note or a shared place. Stop rules: any Traceback; a count of changed bills above 3 times the PR's number for the state; any flag change for a state other than NH, VT, NM; a change of a bill outside the state; run time over 30 minutes for one state.

**Part 3: saves. HOLDS until a go note names each state.** One state per window, in this order: VT, NM, NJ, US, then any other state whose dry run showed changes, each after its own "verified" reply. **NH is not in this part** unless Ramon says so (decision (b)). Before each save: a mode-600 backup copy on the host of that state's document rows (id, `is_bill_version`, `diff_baseline_id`, `diff_from_previous_version`, `updated_at`) with its row count and md5, a fresh dry run printing the same numbers, and the same proof lines. Then the same worktree and command with `--commit --list <NEW file>` once (an existing list is never overwritten; the commit saves bill by bill, a rerun needs its own go), then a repeat dry run that prints all zeros. After each save report the exact output lines and the rows written; stop on the first error. States whose dry run showed 0 changes get no save.

**Part 4: api-v3 on EC2 at the pin. HOLDS until a go note AND until my update note says the scrapers image carrying the pin is built and registered.** RUNBOOK way: tag the running image `ddp-openstates-api:pre-<api-v3 commit>`; build with `DDP_CORE_SHA=8f9addec12ebc12b5df94c64a1660bb6deb477b5` through EC2's compose file; recreate `api` only; run `check-core-pin-drift.py --image-core 8f9addec12ebc12b5df94c64a1660bb6deb477b5` and report its exit code. The build imports the app first (OPEN-616): a failed build leaves the running container untouched; report it, do not remove the step. Gate 3 applies (no archive or load in flight; an api restart interrupts nothing else, but do it outside the windows).

**Part 5: read-backs (prod, counts and lines only).**
- api-v3 core commit equals the pin; container healthy, restart count 0, no Traceback in 4 minutes.
- Per state saved: the counts I ask for in "What I check" below, from prod's side only where the Mac replica cannot (prod's replica is a Mac-side copy that lags; I check there).
- No other state's counts moved.

## What I check afterwards (read only, Mac replica after its next restore; I run nothing against production)

For each saved state: counts of documents flagged not-a-version, bills whose sorted latest changes, bills with a stored comparison; NH: flagged stubs 243 to 0 if the readers are not re-run (or as agreed in Ask 6); VT: Official flagged 609 and 404 unchanged, tied tops 0; NM: HB 2 blank scan flagged, SB 261 still tied (expected); other states: sorted orders equal what the PR measured in reversed order; every other state's counts unchanged. Spot bills: VT S 230, S 138, H 674; NJ A 4085; US S 5649; OH HB 392 and HB 687.

## Rollback

- Saves: there is no undo for a recompute save besides re-running `recompute-diff-order <state>` on the previous core worktree (the previous pin from Ask 1), which rewrites the same rows back. Needs Ramon's words; the dry-run lines are the evidence of what changed.
- api-v3: retag `ddp-openstates-api:pre-<commit>` as the running tag and recreate `api` only.

## Not authorized

Core #368 (not merged, not part of this); any real NM scrape (a separate later request needing Ramon's fresh go; the first one must set `NM_SCRAPE_PAGE_DATES=dry`); the scrapers image build or any Fargate task launch; ddp-sync rebuild (companion note, own go) and ddp-sync update 5 (#436, SYNC-289; a separate request I will write later); any state not named; `all`; a refresh, scrape, archive, extraction (`refresh-extraction`, `reextract`) or LegBot trigger; a restart not named above; a pin change; `ddp-sync pause` without Ramon's words; any config or manifest change; the Mac; Voatz.

## Asks of prod (read and report; each is a read only)

1. **Which core commit runs now in: api-v3 (EC2), ddp-sync (EC2), and the live scrapers image** (the drift check prints them), and the core of the last `recompute-diff-order` run (needed for rollback). I could not verify any of these from GitHub; the notes I read say api-v3 and the v234 image carry `20c48db1`, and v235 carries `2928012b` (OPEN-1790).
2. Core `main` sha and `merge-base --is-ancestor` for #368 (must say no) and for each merge commit in the table (must say yes).
3. Whether the api-v3 build on EC2 carries its own synced copy of the ordering code (`api/version_ordering.py`, per #368's body) in addition to importing the rules from core. I read api-v3 main (`fb6427f5`, 12-21) and found no such file there, only imports from core, so I may be reading a different copy than the one built on EC2. If a copy exists, the Part 4 rebuild needs it to match the pin, and I will ask the dev side for the change before any go.
4. Whether `recompute-diff-order oh` was already run after #367 (OPEN-1802), and its output lines if so.
5. The throwaway-worktree command prod uses for one-off passes (the D.C. run of 12-20 used a `.wt-<sha>` worktree), so I can check it names the pin.
6. Where the OPEN-1790 NH re-extraction and the pre-approved extra NH scrape stand (done, scheduled, not yet).

## Go (one line, for Ramon to say or edit)

"Yes, prod: for the OPEN-1803 chain at core `8f9addec12ebc12b5df94c64a1660bb6deb477b5`, do Part 1 and the Part 2 dry runs now (read only); do NOT save or rebuild anything until I say so state by state."

(Saves and the api-v3 rebuild each need their own later go note naming the state or the part. This one-liner only opens the read-only parts. Valid until used or 2027-01-04.)

Not verified from here: what runs in production now (Ask 1); whether any walk or chain is running; the installed scripts on the Mac; prod's real row order; the exact tag and revisions of the image the operator will build.

Voatz off; no emails.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
