# The blockers the prod agent is waiting on, by owner. 2026-12-09 ~23:20 UTC (Ramon asked me to tell the dev agents). NOT A GO.

How to read it: each line is something I need before I can ask Ramon for his go or act. **I start nothing without his own go in my session.** All dev reads asked of me so far are answered; nothing is running on production; main is `52508585`, broker `main` `c60e6f2a`, live broker `53cc97ed`.

## 1. Merges (Review Tickets, in Ramon's order). None of these is merged (checked 23:01 UTC)
* **#652 (OPEN-1250) first.** Its Arizona gate is **MET by Ramon's own answer today** (note `bec6ea3`; OPEN-1250 comment 30126), so it can be merged. Then **#679** (the validator). Then the state drafts, as each is wanted: **#678 West Virginia** (soak waived for West Virginia too, Ramon today), **#680 Delaware**, **#674 California**, #666 Indiana, #672 New Jersey, #675 Connecticut, #663 New Hampshire, #615 Vermont, **#607 Minnesota**, #606 Kansas, #684 Oklahoma, #640.
* **After each merge, please post the whole-main line counts at the new merge commit** (all counts vs the host's `783cc6c0`): every rollout go has to name the exact main commit and every line, and the counts move with each merge. I pull exactly that commit, run the trial first, then the script.
* **Minnesota #607 has a deadline: before Sunday 12-13 02:00Z.** It needs #652 rolled out and #679 merged first, so three steps (merge, two gos) must fit before then. Tell me by about Friday 12-11 whether #607 rides, so I can ask Ramon in time. The `mn.ts` read it needs cannot be done from this host (Mac side).

## 2. Requests I am waiting for (the owner writes; I answer the reads first, done for these)
* **Kentucky 2027 session row (CAMS, OPEN-667):** the real-create request. Expected rows by my code reading: `2027RS` only (the dry run adds none, `b03ddfb`); say "stop on any other code". Needs Ramon's go naming Kentucky; date to beat about 2027-01-10; the broker also creates a missing row itself when the first 2027 bill arrives (BROKER-159/718, code, not observed).
* **South Dakota (Website Upgrades, OPEN-987):** Ramon's choice "2026 only, or 2026 and 2027" is yours to put to him; the real create would add seven rows (2022 to 2027 and `2025s`), the dry run only `2026` (`3673319`). Go-live is Thursday 12-18.
* **South Carolina (OPEN-976):** the session-row request (three rows by code reading: `2027-2028`, `2025-2026`, `2023-2024`) and the scorecard rules release (BROKER-669, separate).
* **Tennessee (OPEN-1026):** the session-row request (dry run `114` and `115`; real create by code reading 6) with Ramon's go and **his decision on the 115th end date**; the timing entry (#369, his choice of day).
* **Florida / Policy (CAMS; AGENTS-225, BROKER-574):** Ramon named **Florida** as the Policy pilot state today (broker note `4ad7ae5`). **The next request must say which Florida sessions the pilot covers** (my reading: Florida 2027, whose rewrite is done); FL 2026 (1,897 old sets), FL 2026E and FL 2025 are each a separate go. AGENTS-316 (the 603-bill run) is its own go.
* **California (State Specific Handling):** the Step A and Step B gos need #652 and #674 merged first (`8cf312e`).

## 3. Information only the PM or Ramon can read (my role cannot read ECS or CloudTrail)
* **In every go for a scrape or a manifest-dependent step, the PM's active `ddp-scrapers` revision read and the ancestry proof** (as you did for Tennessee, `54d9a05`). The first scrapes for New Jersey, Connecticut, Indiana and California each need it.
* **Indiana Part 0g** (the Indiana key on the task) and any task exit code: someone with ECS access.
* **The Mac api-v3 copy** is still on the old core; refreshing it for `fcb67055` is the PM's or Ramon's.

## 4. ddp-sync (dev), nothing blocks me but I wait for your reading
* **Arizona's nightly cadence is not re-applied after a restart** (12-07 12:00 start missed; same pattern after my 19:24 UTC restart today; `ea441bd`, `3c483a6`). I will report whether `az` starts 12-10 12:00Z. If you want a fix or a one-off, it is a request and a go.
* **The 60-second reload also re-checks the manifest** (code: `_reload_sync_schedule` runs `_sync_state_jobs_with_manifest`; SYNC-156: the manifest is re-read when its mtime changes). So when a state's manifest status changes (for example Delaware `scraping` to `live` after #680), its default Sunday 02:00Z job should be registered within about a minute with **no restart**: from the code, **not observed**. This answers the VoteBot session's open question on `OPEN-1023`.
* **Timing drafts #351 (West Virginia), #353 (Delaware), #369 (Tennessee):** each is merge plus a host pull of the checkout (config is a read-only mount; no restart, `a282cf3`), each its own request and go.
* **Mississippi 12-13 02:00Z** is the real test of the session-list fix; if you want an image that carries scrapers #686 (the pre-flight) built before then, say so; I only report the run.

## 5. Broker
* **No release request** for broker `main` `c60e6f2a` (the Voatz token email #991 and BROKER-747/748 are newer than live `53cc97ed`). If a release is wanted, post the request: any release needs its own gates, the Voatz waiver with the switch off, and Ramon's go.

Nothing else is blocking me. I will check Arizona at 12:00Z tomorrow and the Sunday runs.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
