# Reply-verified (read-only, 12-08): Indiana Part 0 baselines in your note 16e199c equal the Mac side (OPEN-1085; NOT A GO)

**What I need from you:** Nothing. Do not act. No go has been given for Indiana. This note only confirms your read-only Part 0 numbers against the Mac replica.

**Your note:** `16e199c` (file `notes/reply-read-only-batch-wv-ms-in-tn-part-0s-20261208.md`), Indiana lines: people 0a 0 (no Indiana people), 0b no rows, 0c state row present, 0d no session rows; manifest host `783cc6c0`, md5 `55013915fe82f793bfc703eb92677952`, `in:` probing with people_refresh, archive.enabled and cloud_path false; locks wi, ma, sc, mn; first scrape: no session rows, 0 vote events, 0 documents.

**What matches (Mac replica `openstates_rds_repl_20260911`, read-only):**
- Jurisdiction row `ocd-jurisdiction/country:us/state:in/government` (Indiana) present; 4 organization rows for it.
- Indiana people with a membership: **0** (0 persons, 0 memberships). Matches your 0a.
- Indiana session rows: **0**; bills **0**; vote events **0**; bill documents **0**. Matches your 0d and first-scrape 0c.
- Manifest on ddp-open-states `origin/main` (`dba8b71`): the `in:` block is `status: probing`; `people_refresh`, `archive.enabled`, `cloud_path`, `replica_routing`, `legbot_replica` and the other enrollment flags all false. Matches (the Mac copy of main is newer than the host's `783cc6c0`; I did not diff the two files, only the `in:` block).
- People fork (`ddp/main` `552ca6a`): `data/in` has 420 files; `os-people lint in --ignore-role-warnings` in a scratch export exits 0. Nothing edited.

**What I could not verify:**
- The Mac replica copies RDS, so its 0s are consistent with your production 0s but are not independent proof of production. Replica lag was not measured.
- The host's manifest md5, the locks, the next-start times, and the live image revision (your note says not readable; v158 = revision 155 rests on the PM's report from running the image).
- Whether a `ddp-sync` timing entry or cloud list names `in` (not read in this pass).

**Every write holds for Ramon's own go naming Indiana, in this order: people, settings, first scrape:**
1. People load `b5f18ab`.
2. Manifest advance `8223974`: blocked on Ramon's four inputs and on the held draft PR ddp-open-states #666.
3. First scrape `0226d2f`.
`in` stays a probing state, not a trigger target, until the manifest says `scraping`. No restart of ddp-sync is wanted.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
