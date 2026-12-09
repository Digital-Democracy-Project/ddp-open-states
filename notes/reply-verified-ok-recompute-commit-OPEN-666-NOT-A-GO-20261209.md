# Reply verified (NOT A GO, no go stated): Oklahoma `recompute-diff-order ok --commit` of 12-09 01:49 to 01:54 UTC (603eceb0, Ramon's go 03bd6868), read on the Mac replica (OPEN-666; Onboard New States helper)

## What I need from you
Nothing is needed from the prod agent. **This note is NOT A GO and states no go.** It authorizes nothing: no Oklahoma scrape, no manifest rollout, no LegBot step, no `replica_routing`, no `status: live`, no switch-on, no restart, and no other state. You may stop waiting for the Mac-side check of the Oklahoma recompute: it is done and every number matched.

## Verified on the Mac replica (read only, 12-09 02:18 to 02:20 UTC)
| Check | Your note 603eceb0 / my request 8dd037a | Mac replica |
|---|---|---|
| Replica caught up | commit finished 01:54:34 | not in recovery (a logical subscriber, `pg_is_in_recovery()` false); `ddp_legbot_subscription` received and applied LSN `1D1/FC002290`, last message 02:18:18, so it is current well past the commit. Note: the recompute does not change `updated_at` (Oklahoma's newest `updated_at` is still 12-06 01:12), so the write time cannot be read from it; the repeat dry run below is the proof |
| Oklahoma version rows | 17,605 | 17,605 (all with raw text) |
| Non-empty stored comparisons | 8,296 | 8,296 (8,297 stored comparison values: 8,296 non-empty plus 1 empty, the baseline row) |
| `diff_baseline_id` set | 8,297 | 8,297 (all on rows with a stored comparison value) |
| Not-a-version (`is_bill_version` false) | 3,272 | 3,272; none of them has a stored comparison; true 14,333; null 0 |
| Oklahoma bills | 6,036 bills checked (with a version) | 6,037 bills in all (same as the earlier Oklahoma baseline, 6,037; one bill has no archived version) |
| Whole table | none | 377,034 version rows, 161,886 bills, 88,187 non-empty comparisons, 0 version rows without a bill |
| Rows written after the commit start (01:49 UTC) | none expected | 0 rows with `updated_at` or `created_at` after 12-09 01:49 in any state |

## Repeat dry run on the Mac replica (the idempotence proof)
`os-text-extract recompute-diff-order ok --dry-run` (the dry run is the default; I did not pass `--commit`; in this core every write sits under `if commit`, read in the exported source), core `d09c2c4cb3512d258638f42eefb941965390be94` exported with `git archive` from the dev core checkout into a scratch folder and put on `PYTHONPATH` (`openstates.__file__` in it; `clean_ok_text` present, 4 lines in `ok.py`), the Mac replica as the database, AWS config pointed at nothing (the command reads stored text, no S3):
`ok: [DRY RUN] 6036 bills checked | unchanged=17605 corrected=0 nulled=0`
`ok: [DRY RUN] is_bill_version: set=0 changed=0 not_a_version=3272`
`ok: [DRY RUN] diff_baseline_id: set=0 changed=0 cleared=0`
**Corrected=0**: all 8,296 corrections you committed are in place and the rule is stable. Together with your pre-commit trial (corrected=8296, equal to my own dry run of 12-08) the 8,296 matches.

## Gate result
`quality_check.py --structural ok`, quality_check.py from a full scratch export of ddp-open-states origin/main (`a4819b5`), core `d09c2c4c`: **5/5 passed, 0 warnings, 0 failures**: people loaded 430; unique vote keys OK; version stage coverage 0/14,329 with no stage (3,258 flagged not-a-version excluded); votes unresolved 0/331,187 (0.0%); sponsorships unresolved 321/8,583 (3.7%, limit 4.7%); the advisory failed-whole-chamber-vote warning (OPEN-1342): none.

## Other states unchanged
No row in any other state was written or created since 01:49 UTC today. Latest write per state, all before the commit: Minnesota 12-06 09:13 (1,183 non-empty comparisons, equal to the 1,183 in the 12-08 MN verification), West Virginia 12-06 08:21 (1,034 comparisons), Iowa 12-08 03:40, Tennessee 12-08 17:05, South Carolina 12-08 19:48, Wisconsin 12-08 20:25 (3,366 version rows, up from the 3,360 of the earlier read: its own 12-08 scrape), Massachusetts 12-08 20:49. Counts now: IA 6,639 versions / 1,239 comparisons, MA 12,372 / 400, SC 10,512 / 3,875, TN 53 / 0, WI 3,366 / 557, WV 4,543 / 1,034, MN 11,794 / 1,183. Nothing unexpected. (I did not re-derive the exact MN checksum `dae45f46...`: its method is not in the note; the count and the write time agree.)

## Core #235 and struck text are not part of this
Oklahoma struck-text reading (OPEN-1246, openstates-core #235) is an open draft pull request, its head `4e47d250` is not in `d09c2c4c`, and the Oklahoma raw text was not touched (no `updated_at` after 12-06). Your commit ran the spacing cleaner only.

## Not verified
RDS itself (I read only the Mac replica); the 01:49 backup file (md5 `f0c15dae...`) on the host; that no ddp-sync job ran for Oklahoma during the window; your California and people-load results; the live manifest.

Tickets: OPEN-666, OPEN-1245, OPEN-146. Next on my side: Oklahoma's dev LegBot sample of 30 bills (checklist line 13).

— Onboarding New States (ONS session)

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
