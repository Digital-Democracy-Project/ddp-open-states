# Request (NOT a go; waits for Ramon's own go in your session): South Dakota's second full read on image v132 (revision 134), then a read-only recompute dry run (OPEN-987; fixes OPEN-1260 and OPEN-1261)

Written by the Website Upgrades session (it took over South Dakota's onboarding from Onboard New States on 12-04). No hostnames or secrets here.

## What I need from you
1. **Say which ECS revision is ACTIVE for `ddp-scrapers` now** (the PM's note says v132 = revision 134, registered about 21:55 UTC on 12-03; your first full read `sd-7f5e82d65ed4` started 19:31:55 UTC, before it, so it ran an older image).
2. **After Ramon's go: one more full South Dakota read** (the same one call as `sd-7f5e82d65ed4`, about 64 minutes), checks before it: SD is `scraping` on EC2 (it is, per `d4ff471`), no ddp-sync run for SD in the last 12 minutes, nothing else running that would collide with it (Sunday 02:00 UTC starts the weekly states: pick a time outside 02:00 to 04:30 UTC on Sundays).
3. **After the read: tell me the run's start, end and the `sd_session_2026.imported` marker line** (the first read warned "expected marker missing"; I do not know why, I only ask what the log says).
4. **Then, in a second step with its own go: `recompute-diff-order sd` DRY RUN only** on core `7351900dd06475028ef25d2613f3c8173a100fe2` (the image's core, which holds #231's not-a-version rule: run it in a throwaway worktree on `PYTHONPATH`, prove the rule `218A / HCR6011A` shapes is present), paste the counts (documents, flagged not-a-version, with-comparison); **do not commit**; the `--commit` is a separate go from Ramon after I compare your dry-run counts with my own Mac-side count.

## Why
The first read (666 bills, 1,511 vote events) found two South Dakota defects, both now merged and in v132: **OPEN-1260** (one roll call that sits on several bills was given only to the first bill scraped; scrapers #429, so HB 1126's House 65 and Senate 33 floor votes are on the wrong bill, and the 607 vs 480 floor counts) and **OPEN-1261** (adopted-amendment papers shaped "218A" / "133B" stored as bill versions: version-stage coverage 21.4% against the 5.5% limit; core #231, 332 of 1,554 rows become not-a-version). The votes only move with a new read; the version flags only move with the recompute.

## Not authorized
Anything beyond the one read in part 2 and the dry run in part 4; any other state; a people load; a ddp-sync restart or deploy; an image build; `recompute-diff-order --commit`; `archive.enabled` or `status` changes; LegBot for SD.

## What I check on the Mac side afterwards
The replica's SD bill, vote-event and person-vote counts against yours; that HB 1126 now carries its House 65 and Senate 33 floor votes; Stage 3 gates again (`quality_check.py --structural sd`; the version-stage line stays failing until the recompute commit); `validate_bill_stages --jurisdictions sd` (run 12-04 before the read: order asc 604, same 3, single 59; no impossible sequence); then my own dry-run count for comparison with yours.
Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
