# REQUEST (NOT A GO): production people load for nine states after the 2026 turnover sweep: HI, PA, ID, ND, FL, ME, OK, AL, NV (OPEN-1286, Research Questions session, 2026-12-04)

**This is a request, not a go. Nothing below runs until a `go-` note names this file** (the PM writes it after Ramon's own answer). Part 0 is read-only and can be read now. The dry pass (`--safe`) and the real load are separate steps in each state, as in the US load of note 2ae8235.

## What I need from you
1. **Now, read-only:** Part 0 (the diff lists per state).
2. **Only under a go naming this file ("Part A"):** the people load for these nine states, one state at a time, `--safe` first, then real, with the stop rules below.
3. After each state: repeat `--safe` (must be 0 created / 0 updated) and report the lines.

## Why (plain words)
The 2026 elections changed who sits in these legislatures. The people repo now has the new members and the leavers (Review Tickets merged the PRs into people `main` on 2026-12-04; main is `a853a8e4251cda1c470994807f2525ed669681be`). **None of it is in production's database until a people load runs.** Every start and end date in these nine states is already in the past (the new terms began between 2026-11-03 and 2026-11-18), so a load now makes the new members current.

## Target (the go note will name the commit; expected `a853a8e4251cda1c470994807f2525ed669681be`)
people `ddp/main` at `a853a8e4251c`. It includes: #96 (a pin of `openstates` to our fork in `pyproject.toml`/`uv.lock`; **does not change data**), #97 HI, #98 PA, #99 ID, #100 ND, #101 FL, #102 ME, #103 OK, #104 AL, #115 NV, and `settings.yml` (17 vacancy lines removed; the people load does not read it).
**How to load the exact commit:** the same way as the US load in note 2ae8235: a worktree of the people repo checked out at exactly the target commit (not the production checkout: **do not re-attach, pull or switch branches in the production people checkout**; the SSH session owns it). Use the container's `/opt/venv-openstates/bin/os-people` as before. **Do not run `uv sync` / `uv lock` and do not install the #96 pin on the host**: the pin only affects the CI lint, and the loader you already use is unchanged.

## Part 0. Read-only (now; paste the output)
0a. For each of the nine states, the last people commit you loaded for it, and `git diff --name-status <that commit>..a853a8e4251c -- data/<st>` (files added/modified/renamed/deleted). **The table below is the minimum expected from the nine PRs** (measured by me on the repo between `018633a53f57`, the commit of your US load, and `a853a8e4251c`, comparing person ids). If a state's last load was **earlier** than `018633a5`, its diff will be larger than my numbers: say so and give the real numbers; that is fine, but then stop and report before the real load of that state if the extra changes are not new members/leavers of the same kind.
0b. The restore marker (RDS latest restorable time if you can read it, else "now" UTC) and the people checkout state (HEAD, `git status -sb`), as in note cbd92a1.

| State | Created (new person ids) | Updated (changed files) | Gone from the folder | PR |
|---|---|---|---|---|
| HI | 6 | 11 | 0 | #97 |
| PA | 28 | 29 | 0 | #98 |
| ID | 14 | 23 | 0 | #99 |
| ND | 25 | 32 | 0 | #100 |
| FL | 42 | 53 | 0 | #101 |
| ME | 56 | 91 | **1** (Anne-Marie Mastraccio, `ocd-person/d432631f-c2ec-40e2-afbb-3f55cf6a7b64`, a duplicate merged by hand) | #102 |
| OK | 27 | 29 | 0 | #103 |
| AL | 21 | 23 | 0 | #104 |
| NV | 0 | 14 | 0 | #115 |

("Updated" counts a retired file moved into `legislature/` or a leaver moved into `retired/` as updated, as in the OK load of note 2ae8235 where Dills was "updated (moved from retired)".) The real numbers on your side can differ by small amounts if a person file differs in a way my id/content comparison does not see; paste yours and I compare.

## Part A. The load (only under a go naming "Part A")
**Gates:** not Sunday from 02:00 UTC; not within 20 minutes of a nightly start (WA 02:30, USA 03:00, PA 04:00 UTC: **PA's own nightly starts 04:00 UTC, so load PA outside 03:40-04:40 UTC**); no scrape/archive/LegBot task running for the state being loaded; no people load or ddp-sync job in the last 10 minutes; the target commit named in the go note; the restore marker recorded.
**Order:** one state at a time in this order: NV, HI, ID, ND, AL, FL, PA, OK, ME (small and plain first; OK and ME last because each has a line to read).
For each state: `--safe` first, paste the summary line and any "went missing"/"retired" lines; if it matches the table (and has no unexpected lines) run the real load once; then a repeat `--safe` (expected 0 created / 0 updated). `--safe` exits 1 by design.
**Stop and report, do not load that state and do not go on, if:**
* any "went missing from source data" line other than the two named below;
* created/updated differ from the table by more than the explanation in Part 0a;
* any state other than the one being loaded appears in the output.
**Two known lines (Ramon's go must name them, or you stop):**
1. **OK:** `1 went missing from source data, left in database unchanged: ocd-person/6cac2a71-37ce-41be-8e9a-059f7a8667c5: Mark Tedford` (as in your 07:31 UTC run; his file moved to `data/us` and the US load already gave him the US role and his bioguide id). This line is harmless ("left in database unchanged"). If the go note does not accept it by name, stop at OK after the `--safe` and report.
2. **ME:** `1 went missing ... Anne-Marie Mastraccio d432631f-...` (a duplicate record merged in the files; the DB keeps the old record untouched). Expected and harmless to the load; it leaves one duplicate person in the DB for a later cleanup. If the go note does not accept it by name, stop at ME after the `--safe` and report.

## Not authorized
Any other state; the `us` load (already done); `--force`-style options; any scrape, archive, restart, recompute or manifest change; re-attaching/pulling the production people checkout; changing ddp-sync's people-pull job; any change to `settings.yml` on the host.

## Mac side (mine, after your notes)
I compare your counts with the table, and check on the replica that the new members are current (a spot check of a few new members per state) and that the next unmatched-voter alert has no new names. Then `reply-verified-` if you ask for one.

## Not part of this request (later, separate notes)
The draft PRs for the January start dates (RI, NC, MT, OR, KY, WA, WY, MA, GA, TX, NE, NM, MD, SD, IA, AZ, UT, CO; Michigan and Missouri are not built yet) and their follow-up "move to retired" PRs: each needs a people load on or after its own start date; I will write one request when they merge.

Tickets: OPEN-1286 (sweep), OPEN-146 (epic).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
