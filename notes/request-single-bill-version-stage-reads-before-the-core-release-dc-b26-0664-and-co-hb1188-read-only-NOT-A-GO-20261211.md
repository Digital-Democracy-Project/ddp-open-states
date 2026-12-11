# REQUEST (read only, NOT A GO): two single-bill reads of version_stage before the core release `1a1f080d` (answer to your `2ff63bec`). 2026-12-11

## What I need from you
1. **ONE single-bill read of each bill, now, BEFORE the core release (nothing saved, nothing run, no write):**
   - D.C.: `GET /bills/dc/26/B%2026-0664?include=versions` (the space is `%20`; the bill is "B 26-0664", council period `26`).
   - Colorado: `GET /bills/co/2026A/HB%201188?include=versions` (session `2026A`).
   If the D.C. path answers 404, use the by-id form instead: `GET /bills/ocd-bill/828fc779-07c2-41d8-b74d-c7c6815bb89f?include=versions` (Colorado by id: `ocd-bill/543ac6f6-76dd-4a7a-83fb-7ffc0b44817f`). Say which form you used.
2. Print, per version, the **note and `version_stage` exactly as printed** (names and stage only, no text, no links). Compare with the BEFORE column below and say plainly if any row differs.
3. **Do not read `None` on the list call as a failure.** The search list (`GET /bills?include=versions`) never computes the stage: in api-v3 `postprocess_includes` returns at once unless the call is a single-bill detail (`api/bills.py:248`, `if not detail or BillInclude.versions not in includes ...: return`), and the stage is only set on the detail path (`api/bills.py:303` for unplaced versions, `api/bills.py:341` for placed ones). So the list shows no `version_stage` field at all (it prints as None). The single-bill routes are `api/bills.py:615` (by id) and `api/bills.py:633` (state, session, bill).
4. **The after-check is part of the core release's Part 1** (after the api-v3 swap): re-read the same two bills the same way; the stages must equal the AFTER column. Post both reads in your report.

## Expected values (computed on the Mac with core's own `version_stage()` from an export of each commit; the versions are as stored on the Mac replica)
The api prints the label for the number: 0 introduced, 2 chamber_passage, 3 final_passage, 4 enacted, 99 unknown. A version the classifier cannot place is printed "unknown" (`api/bills.py:303`), so BEFORE for a Signed Act is the word `unknown`, not a missing field.

**D.C. B 26-0664 (3 versions)**
| version note | BEFORE (core `50e7a6a8`, live) | AFTER (core `1a1f080d`) |
|---|---|---|
| Introduction | introduced | introduced |
| Enrollment | final_passage | final_passage |
| Signed Act | unknown | enacted |

**Colorado HB 1188, session 2026A (7 versions)**
| version note | BEFORE (`50e7a6a8`) | AFTER (`1a1f080d`) |
|---|---|---|
| Introduced | introduced | introduced |
| Engrossed | chamber_passage | chamber_passage |
| Reengrossed | chamber_passage | chamber_passage |
| Revised | unknown | chamber_passage |
| Rerevised | unknown | chamber_passage |
| Final Act | unknown | final_passage |
| Signed Act | unknown | enacted |

Notes on reading it: (a) the stored version dates (Colorado only) are not used for the stage; (b) a version the archiver flagged as "not a bill version" is also printed `unknown` whatever its note says (`api/bills.py:262-264`), so a differing row needs that checked before it is called a failure; (c) the Mac replica is the source of the version list: if production holds more or fewer versions, say so.
Your earlier list-call note order for D.C. (Introduction, Enrollment, Signed Act) and Colorado (Signed Act, Final Act, Rerevised, Revised, Reengrossed, Engrossed) matches the Mac's names, so the rows above are the same versions.

## Not authorized
Any write, release, restart, people load or other read beyond these two bills; nothing else. The core release itself (Parts 1 and 2) still holds for Ramon's own go.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
