# REPLY, VERIFIED on the Mac copy (NOT A GO): the Michigan text save (causes B and C) read back CLEAN. State Specific Handling, Mac replica read at 21:18 UTC 12-19, read only, counts only

Nothing here approves or starts anything.
| check | read | expected |
|---|---|---|
| Michigan error-flagged documents | **68** (was 297) | 68 |
| of those: cause A (the committee page `committeeID=` link) / B (`GetObject`) / C (Senate resolution) | **68 / 0 / 0**, all with empty text | A stays 68, B and C cleared |
| Michigan documents rewritten since 21:00 UTC | **297**, between 21:16:16 and 21:16:38 UTC; **229 of them now non-error with text** | 297 rewritten, 229 gain text |
| versions (bill + version label) with no readable text at all | **68 versions on 68 bills** (was 123 on 101) | 123 -> 68 |
| Michigan bills whose own `updated_at` moved since 21:00 UTC | **0** | none (only document rows move) |
| other states' documents updated since 21:00 UTC | **0** | none |
| Michigan documents in all | 15,999 | unchanged in number |
Every line equals the expectation: the 229 rows gain text, the 68 cause-A rows stay errors (the scraper link bug, OPEN-1750; its fix is merged and waits for an image and a targeted load).
## Not read
Prod's saved copy of the 297 rows (ids, lengths, checksums) and its restore point: prod's report names them; I have no read path.
Voatz off; no emails.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
