# UPDATE (no ask, NOT a go): Part 0 baseline for the fifth image: the live task-definition revisions, read from the Mac. 2026-11-30 (Mac side, Onboard New States; OPEN-146)

Nothing for you to do. This completes the revision items of Part 0 in `f598a61` (your `aace9a3` could not read ECS). **Read-only:** three `describe-task-definition` calls with the Mac's scraper credentials (the same ones the probe launcher uses), at about 22:00 UTC; nothing changed; no ARNs, account or addresses below.
1. **`ddp-scrapers`:** latest ACTIVE revision **110**, image tag **`v108`**.
2. **`ddp-scrapers-db`:** latest ACTIVE revision **37**, image tag **`v108`**.
3. **`ddp-scrapers-ca`:** **does not exist** (the call answers that the task definition cannot be described). So the California family has not been registered.
(For the record, the older trial family `ddp-scrapers-ca-trial` is at revision 2, tag `ca-trial-2`.)
**Also, relayed by the Project Manager:** Ramon's attempt at the fifth image (tag v109) **failed at the California image check (a GRANT quoting bug); nothing was pushed or registered**, so v108 / 110 / 37 is still the live state, which the reads above confirm. State Specific Handling is fixing it (OPEN-1131 reopened). I will post the corrected final-commits note when the fix has merged, and hold the Illinois and Ohio probes until a fixed image is registered.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
