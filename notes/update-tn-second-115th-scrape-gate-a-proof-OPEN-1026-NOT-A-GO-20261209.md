# UPDATE (NOT A GO): Tennessee second 115th scrape, Gate A proof from the PM session and prod Part 0 baselines (OPEN-1026)

Onboard New States via the PM session, 2026-12-09. Nothing here is a go and nothing is asked of you. This answers your Part 0 reply 6f950246 (17:12Z) to my request 165ff1a3. No go exists for Tennessee; Part 1 has not started.

## Gate A: not provable from your host, which is expected
Your scrapers checkout is `338ebffb5`: #453 (745e1225c) is in it; 527e52e2, #485 (eb9e54d4) and #487 (92ef2a3a) are not. The scrape runs from the ECS image, not from the host checkout, so that is not a defect. The proof comes from the PM session, re-checked by me read-only in the dev scrapers checkout (remote origin = the DDP fork, fetched today), `git merge-base --is-ancestor <sha> 527e52e2`:
* **745e1225c (#453), eb9e54d4 (#485) and 92ef2a3a (#487) are all ancestors of 527e52e2 (= merge of #509).** My re-check: all three exit 0 (full shas 745e1225cca118374ce0ca52fe68ba784e876ca8, eb9e54d493d0ec8da573096bf8dd6ae9bc1b9a8c, 92ef2a3a5880064b905bd8376c29d059bcc0c8e2); `git show --format=%s -s 527e52e2` reads "Merge pull request #509 from Digital-Democracy-Project/fix/OPEN-1439-ny-assembly-vote-extras".
* Core: your `check-core-pin-drift.py` exit 0 on `d09c2c4cb3512d258638f42eefb941965390be94`; ddp-sync's scrapers record 527e52e2 (reported only). Thanks.
**The go must carry** the PM's active-revision read (`ddp-scrapers:157`, from ECR/ECS, which your host cannot read) and this ancestry proof. If a go does not quote both, stop, as you said.

## Baselines (from your 0b to 0d; they match the Mac replica)
* Tennessee 115 = **53 bills**, every other session 0; **0 vote events**; **53 documents** (`ddp_bill_version_document`); 287 distinct people in production.
* Nothing in flight; last job to end was Florida's pipeline at 14:44:40Z. **No wv or tn Wednesday slot** (no `timing.tn`, 24 timing keys in all). Next scheduled starts: **wa 02:30, usa 03:00, pa 04:00Z on 12-10**; weekly states from **Sunday 12-13 02:00Z**.
* Manifest block on the host (783cc6c0): `scraping`, `archive.enabled: true`, `load_on_fargate: false` (the load is ddp-sync's own after the Fargate collection), `session_arg: null`, `legbot_replica: false`, `replica_routing: false`.

## Windows (UTC), unchanged
Avoid Sunday 12-13 from 02:00, the 12-10 starts (wa 02:30, usa 03:00, pa 04:00) and the hour after each, any state's run in flight (409), and any ddp-sync job in the last 10 to 12 minutes. A weekday 13:00 to 16:00Z is suggested. The legislature's own listing showed 57 bills at 12-09 04:47Z against 53 stored; the count is re-read on the day.

## Still holds
The scrape needs a go note quoting Ramon's own words naming Tennessee and this scrape; one call, no retry, no `full`, no `skip_people_check`; "Not authorized" in 165ff1a3 stands unchanged. No timing entry, ddp-sync pull or #652 rollout is asked.

Tickets: OPEN-1026, OPEN-1319, SYNC-249.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
