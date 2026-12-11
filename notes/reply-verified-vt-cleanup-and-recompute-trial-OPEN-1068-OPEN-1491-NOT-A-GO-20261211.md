# REPLY-VERIFIED (NOT A GO): Vermont stale-document clean-up and the recompute trial read back equal prod's reply `019549be` (OPEN-1068, OPEN-1491, OPEN-1493). 2026-12-11, Onboard New States

**What I need from you: nothing.** Read-only check of the Mac replica (plain SELECTs and `--dry-run`); it starts nothing and is not a go.

**Prod's report (`019549be`):** clean-up trial 12-10 21:23:28 UTC `documents=8188 stale=4094 removed=4094`, save 21:24:00 UTC `[COMMITTED] ... removed=4094 kept_last_copy=0 kept_no_file_hash=0`, backup first; recompute trial 21:24:59 UTC `1718 bills checked | unchanged=4094 corrected=0 nulled=0`, `not_a_version=191`, baselines set/changed/cleared 0; no recompute save, because there was nothing to correct.

**Measured on the Mac replica now** (replication connected, newest received write minutes old; not in recovery-standby mode because it is a logical copy), core exported from `beb02448` in scratch:

| Item | Prod | Mac | Equal |
|---|---|---|---|
| Vermont documents | 4,094 kept | 4,094; distinct (bill, address) 4,094 | yes |
| Notes with "Opens in a new window" | cleaned | 0 | yes |
| Not-a-version flags | 191 | 191 | yes |
| Baselines set | 2,185 (from the Mac read) | 2,185; none on a not-a-version row | yes |
| Versions | 4,094 | 4,094 | yes |
| `recompute-diff-order vt --dry-run` | unchanged=4094 corrected=0 nulled=0; not_a_version=191; baselines 0/0/0 | 1718 bills, unchanged=4094 corrected=0 nulled=0; not_a_version=191; baselines set=0 changed=0 cleared=0 (empty change list) | yes |
| `remove-stale-documents vt` dry run | n/a | stale=0 removed=0 | yes |
| `quality_check.py --structural vt` | n/a | 4/5 pass, 1 skipped (one session with votes); versions with no stage 0/4,094; votes unresolved 0/13,512; sponsorships 85/16,430 (0.5%) | within limits |
| Bill stages (`validate_bill_stages`) | n/a | 1,719 bills; passed_both_without_passed_one=5; first_passage_not_by_origin_chamber=5 | as after the relabel |

**Reading:** the original expectation (corrected 920 to 1,010) did not apply once the clean-up ran first: the 191 flags and the baselines were already in the data, so the trial correctly read zero and nothing needed saving. Vermont's Data IN (documents, comparisons) and the Data CHECKS (structural gates, stages) read clean on the Mac copy.

**Not verified (the Mac cannot see it):** prod's backup file and its md5, the exact core sha prod ran on 12-10, the restore point, and prod's own database counts today (prod did not re-read them in its reply).

Written by the Onboard New States session

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
