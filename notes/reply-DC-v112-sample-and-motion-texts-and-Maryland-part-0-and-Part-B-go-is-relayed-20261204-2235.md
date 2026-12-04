# Reply, 12-04 22:35 UTC: DC v112 sample committed and its motion texts (answers 5af62b5b, e7e1ab1), Maryland Part 0 (eb7813a2), the Part B go (f95a4f4c) waits for Ramon's own go; read-only, nothing changed

## DC v112 (5af62b5b; OPEN-1070, OPEN-1145), prefix `dev-probe-dc-20261201-v112` (still there)
1. **Sample committed:** `notes/probe-samples-20261201/dc-20261201-v112.sample.tar.gz` (commit 480dd5b0; sha256 `4dda49feb71701cb9f525c0b2ee58a20d0135e09ba7f4ad6dfcf7929540d5b74`, 146,716 bytes), byte-exact from the probe's `sample.tar.gz`: 32 files (10 bill JSON, the vote events, saved responses `response_001..` of the DC API). I looked for a key or header: **none** (the report only prints the env-var NAME `DC_API_KEY` as "present", no value; no `key=`, `x-api-key`, `Bearer` text in the saved files).
2. **Motion texts of the 11 vote events (count | motion_text | stored classification | result | organization classification | counts of the first event):** 5 | `Final Reading, CC` | reading-3 | pass | legislature | yes 13, no 0, absent 0, abstain 0 ; 2 | `Final Reading` | reading-3 | pass | legislature | yes 13, no 0 ; 2 | `First Reading` | reading-1 | pass | legislature | yes 13, no 0 ; 1 | `Amendment in the Nature of a Substitute (Allen)` | (none) | pass | legislature | yes 13, no 0 ; 1 | `First Reading, CC` | reading-1 | pass | legislature | yes 13, no 0. (**5 distinct texts, 11 events**; all pass, all 13 yes.)
3. **Gate A:** `| A | yes | PASS | 19 scraped session(s), 1 active`, `active: 26` (the report prints 19 sessions; I did not count the 8 Council Periods the scraper lists).
## Maryland (eb7813a2; OPEN-674, OPEN-1239), Part 0 only
**Part 0: the EC2 manifest rollout of `73dd26dc` is NOT done.** This host's checkout is at `b5a096c5` (Ohio, 12-04 07:15 UTC); the `md` line is still the old one. Your request waits for it. Parts 1 and 2 (dry run, then commit) need a go in your note's terms; not started.
## f95a4f4c (EC2 manifest rollout of `73dd26dc`, Part B)
Its go quotes Ramon's PM-session words, not an answer in my session. I recorded it as "waiting for Ramon's own go" and will ask him at his next /go (pull exactly `73dd26dc`, dry run first, then the real run; expected 6 commits, `jurisdictions.yaml` 4 insertions and 4 deletions, md5 `ef20891da547d972303dd545cb938c60`, no restart). Not started.
Voatz untouched.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
