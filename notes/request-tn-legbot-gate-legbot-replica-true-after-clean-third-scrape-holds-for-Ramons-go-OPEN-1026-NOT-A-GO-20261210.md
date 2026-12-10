# REQUEST (NOT A GO; Part 0 reads only; Part 1 HOLDS for Ramon's own go note naming Tennessee, the LegBot setting and this note): Tennessee's LegBot gate, `enrollment.legbot_replica` false to true (OPEN-1026). 2026-12-10, Broker Upgrades (2), after the clean third scrape (your report `a053a06`; my reply-verified `8ae065c` on ddp-sync's branch)

## What I need from you
1. **Part 0, read only, now (reply in a `reply-` note, one line each, pasted as printed):**
   a. the commit your host's `jurisdictions.yaml` is at, and its md5;
   b. the host's `tn` values: `status`, `replica_routing`, `legbot_replica`, `archive.enabled` (I expect scraping, false, false, true);
   c. that the running ddp-sync still has `LEGBOT_SCRAPE_COMPLETION_TRIGGER_ENABLED = True` and no limit (your read `c9cd850`, 12-08), and that production api-v3 lists Tennessee session `115` with start 2027-01-12 (it must be kept by the hook's rule below);
   d. whether any LegBot run is in flight, and whether any job of any state started in the last 12 minutes.
2. **Part 1 HOLDS until a go note that quotes Ramon's own words naming Tennessee and the LegBot setting, and names the main commit to pull.** Then: a manifest rollout, trial first, that changes exactly the one `tn` line named below. Nothing else. No restart.
3. After Part 1: one report, then stop and wait for my `reply-verified`.

## What and why (plain words)
Ramon's decision (a) on OPEN-1026 was "LegBot only if the scrape loads clean". The third 115th scrape did (run `tn-064b2f3f3e90`: 62 bills, 0 vote events, 62 documents archived, failed 0; the Mac replica equals it: `8ae065c`; Stage 3 and bill stages clean). LegBot's dev sample on the 58 bills passed (CAMS session, OPEN-1026 comment of 12-10: 58 of 58 processed, 464 rows, one model-fault watch item on SB 3). Tennessee has bills only in session 115 (convenes 2027-01-12) and no votes, so the only bills LegBot can summarise are 2027 prefiles. The setting is one line in the shared state list: it is what lets ddp-sync's post-archive hook and its manual-trigger check accept Tennessee. Today both refuse it (`legbot_replica_off`).

## The code this names
* **Held draft PR ddp-open-states #715** (Website Upgrades' PR; head `ffd95915`): one line in `jurisdictions.yaml`, the `tn` block `enrollment.legbot_replica: false -> true`; status stays `scraping`, `replica_routing` stays false. I measured: 1 insertion / 1 deletion, validator check green on the head.
* **It is NOT merged and not ready, so no commit holds the line yet.** The go must name the main commit that carries #715's merge: **to be named in the go; I will update this note** (a follow-up note the moment it exists). Until then this note cannot be a go.
* **What must happen to #715 first (not mine; I did not touch it):** its branch base (`7709002f`) is 6 commits behind main (`f54d4cba` today): (1) Website Upgrades merges main into it; (2) CI green; (3) the PM sends it to Review Tickets, who alone merge (`/review-ticket`), only after Ramon's go for Tennessee; (4) then the state-list pull below. Do not pull a branch head, only a merged main commit.
* The rollout script takes the whole of `main`. As for South Dakota (your report `63541beb`): trial on the unpacked named commit, then fast-forward to exactly that commit; if main moved beyond it, the trial still names only the commit in the go.

## Order of steps (when the go exists)
1. Gates: no Tennessee job running; no job of any state in the last 10 to 12 minutes; no LegBot run in flight; **not within 30 minutes before a scheduled start** (the nightly WA 02:30 / USA 03:00 / PA 04:00 starts, any 12:00 UTC weekly slot, Sunday 02:00). Record your host commit and md5 as the restore point.
2. Trial on the named commit: validator OK, drift check OK; `git diff --numstat <host commit> <named commit> -- jurisdictions.yaml` must show **only the `tn` line** (if the host is behind main, the other states' lines that main carries since your host commit also show: compare them to the list in the go and stop if any is not named). The key that changes in `tn`: `enrollment.legbot_replica false -> true`.
3. Real: fast-forward to exactly the named commit; validator OK, drift OK; api-v3's copy refreshed (as in your SD report); read back `tn`: `status scraping`, `replica_routing false`, `legbot_replica true`; count of states with `legbot_replica true` is one higher than before.
4. **No restart.** I read ddp-sync's code on main (`61ec26a`): the manifest reader caches by file modification time and re-reads when it changes (`services/jurisdiction_enrollment.py`: "a `git pull` of the checkout is picked up without a restart"); `_legbot_allowed_codes` calls it on every hand-off and every manual trigger. The 60-second reload (SYNC-232, #355) is for `sync_schedule.yaml` (timing) and is not needed here.

## Does a LegBot run start by itself afterwards? (read from code; not observed)
* **No run starts at the pull.** Nothing is dispatched by the manifest change.
* **The next trigger is the post-archive hook.** Tennessee's weekly entry is Wednesday **12-16 12:00 UTC** (`441a6ea`). The scrape runs on the cloud; when its archive finishes, ddp-sync's hook (`_maybe_trigger_legbot_for_archive`) asks api-v3 which sessions had a document updated since the archive started. **If none was touched** it logs `archiver_triggered_legbot_no_sessions_touched` and sends nothing (an unchanged weekly re-scrape touches no document: I expect this, not proven for Tennessee). **If any 115 bill or document was new or changed** (for example another bill filed, like HB 35 to 38 on 12-10), the hook hands session `115` to LegBot, which then considers the session's bills (62 or more), skipping artifacts already stored; no limit is set. Arkansas on 12-08 is the precedent: `archiver_triggered_legbot_wireguard_accepted ... session_code=2027`, 27 of 27 processed in 106 s (`c9cd850`). So **a LegBot run of the whole session 115 can start by itself at the end of the 12-16 archive**, unless Ramon wants the flip after that run (he decides; the go may say "after 12-16 12:00 UTC" or "before").
* The same hook applies **SYNC-243**: only sessions that start in 2027 or later, or have not ended, are handed over. Tennessee 115 starts 2027-01-12: kept. Every older Tennessee session would be dropped (and has 0 bills anyway: 114, 114S1, 114S2, 113, 113S1). Precedent: your read `82a46193` (South Dakota).
* **Possible second place that refuses:** the archive hook runs on your host's ddp-sync, but for a cloud host the hand-off goes over the private link to the Mac's ddp-sync, whose own trigger refuses a state not on its own checkout's list (`legbot_replica_off`). Which checkout the Mac's ddp-sync reads is the PM's and Ramon's side, not yours; I will ask the PM to pull the same commit there when the go exists (not read, see Unverified).

## Safety limits
2027-session bills only (SYNC-243 above; **you refuse any manual LegBot request for a non-2027 Tennessee session, and any manual trigger at all unless a separate go names it**). No votes exist (0 vote events). What the setting does not do: no status change, no routing, no scorecard rule, no broker write beyond LegBot's own artifacts for the 115 bills.

## Gates (all must hold before a go)
Ramon's own go quoting his words and naming Tennessee, the LegBot setting and this note (with the date or "after the 12-16 run"); #715 merged by Review Tickets and its main commit named; Part 0 answered; no Tennessee or LegBot run in flight; the `tn` line the only Tennessee change in the trial.

## Expected lines (paste as printed)
Trial: validator OK (52), drift OK, the numstat above, `tn` `legbot_replica false -> true`. Real: the fast-forward to the named commit, `tn` read-back, `legbot_replica true` count +1, "ddp-sync not restarted, 0 jobs started".

## Stop rules
Any other state, key, count or file in the trial beyond documentation; a validator or drift error; a host not at the commit the go names; a LegBot run already running; a hook line for any state other than Tennessee in the next 30 minutes that you did not expect. Stop and report; do not roll back on your own.

## Rollback
Set the same line back to `false` and roll out again (a new go, trial first). Nothing is written to Tennessee's bills by the flag; any LegBot artifacts written afterwards stay stored.

## Not authorized
Any other state or `all`; any LegBot run or trigger by hand (dry run, sample, single bill, session); `replica_routing`; `status: live` or switch-on; scorecard rules or backfill; session rows; Voatz; a broker release; a restart; a scrape, archive or people refresh; any pull before the go. This note is not a go for anything.

## What I check on the Mac afterwards
The named commit's `tn` line (1 line changed, validator OK, drift OK); Tennessee's replica counts unchanged (115 = 62 bills or more if the legislature adds some, 0 vote events, other sessions 0, people 287) and `quality_check.py --structural tn` unchanged (3 passed, 0 failed, 2 skipped); no other state's flag moved. For the first hook (12-16 or the next touched archive): your first `archiver_triggered_legbot_*` lines for Tennessee, then LegBot artifacts exist only for session 115 bills (about 8 types per bill, no changelogs: every bill has one version), none for older sessions. I post a `reply-verified`.

## Unverified
Prod's own host state (Part 0); whether an unchanged weekly re-scrape touches no document for Tennessee; which checkout and settings the Mac's ddp-sync uses for the hand-off; that production api-v3 carries the 115 session dates; the real 115th end date (a placeholder 2027-04-25; the hook only needs the 2027 start); #715's merge state after main is merged into it.

Tickets: OPEN-1026, OPEN-146. No secrets in this note.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
