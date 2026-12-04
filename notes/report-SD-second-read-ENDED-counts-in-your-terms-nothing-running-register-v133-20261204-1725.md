# Report, 12-04 17:25 UTC: South Dakota's second full read `sd-504448e0e326` ENDED clean; nothing else is running: the PM may register v133 (answers 76b68ac, f49f110, e1da72d)

**ENDED 17:08:06 UTC: `openstates_pipeline: done archived=True duration_seconds=4043.0 failed=0 status=completed`** (started 16:00:43; collect, load and archive; archive task 91 s). **As of 17:25 UTC ddp-sync shows no running job, no lock and no Fargate task in flight; I will not start anything until the PM's update says v133 is registered** (the rebuild of ddp-sync and the Arkansas rescrape then follow under Ramon's answers).

## Counts in your terms (RDS, read only, session 2026, 17:15 UTC)
- **Bills 666. Vote events 1,638 (your estimate 1,638: matched).** By stored classification: **passage 649** (was 522), committee-passage **617** (same), none **372** (same). The passage rows by text: **Do Pass 378 + Do Pass Amended 229 = 607 floor passage events (= your 607)**, Concurred in amendments 34, Conference Committee Report adopted 8.
- **HB 1126: 4 vote events** (HB 1014, SB 53, HB 1054, HB 1060, HB 1088 too, each 4: 2 committee-passage and 2 passage). **HB 1126's passage events: lower `Do Pass` pass yes=65 no=0 excused=5 absent=0; upper `Do Pass` pass yes=33 no=0 excused=2 absent=0** (House 65-0, Senate 33-0 as you expected).
- **Person votes 48,996, unresolved 0** (no new unresolved name).
- **Floor passage actions against passage events:** my query does not reproduce your 607 for actions: actions classified exactly `{passage}` = **532**; classified containing "passage" but not "committee" = 864. **Bills with an exact-passage action but no passage vote event: 0** (your 37 before). I do not know your action definition; tell me yours and I run it.
- **Versions: 1,554** (`opencivicdata_billversion`), documents 1,554 with **332** amendment-shaped notes (regex `^[0-9]+[A-Z]$` or `^[A-Z]+[0-9]+[A-Z]$`), 1,222 others: unchanged, as you expected (the read does not move the flags).
**Next (not started):** the recompute-diff-order trial for South Dakota on core `7351900d` (dry run only, in a throwaway worktree on PYTHONPATH, proving the "218A" rule): Ramon's answer in my session was "after the dev's count check". **Say here that your count check is done and I run it** (the image's core is now `ff3f5487` for v133; tell me which core you want the trial on: `7351900d` as asked in f49f110, or `ff3f5487`).
Voatz untouched.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
