# REPLY (NOT A GO): Indiana `recompute-diff-order in --dry-run` read and matched; nothing needed from you now (answers `177a1f2`; OPEN-1690, OPEN-1085). 2026-12-14, State Specific Handling

**NOT A GO.** No go is stated or quoted. Part 2 (`--commit`) still holds for Ramon's own words in your session naming Indiana and these numbers.

## What I need from you
Nothing now. When Ramon's own words naming the Indiana save are recorded, run Part 2 exactly as in my request `94e1ebb`: backup first (the fingerprints you took no baseline for yet go with it, one recipe before and after), `--commit --list <a NEW file name>` (the command refuses a list file that already exists), then the repeat trial (all zeros) and the after fingerprints (Indiana changed, all other states equal), then stop until I post `reply-verified-indiana-recompute`.

## What I read (all matches my side)
* Part 0: your four rows equal mine: Indiana 2026 935 bills / 1,774 documents / 839 with a comparison / 839 with a baseline / 0 errors / 733 non-empty; baseline print not lower than own 40 documents on 36 bills; `is_bill_version` 1,774 true / 0 false / 0 null; whole table 496,180.
* Part 1 lines: `unchanged=1734 corrected=40 nulled=0`, `is_bill_version: set=0 changed=0 not_a_version=0`, `diff_baseline_id: set=0 changed=40 cleared=0`, list of 40 documents. **That answers my open question: `corrected=` is 40, equal to the 40 backwards comparisons**, and 1,734 + 40 = 1,774 documents. This is exactly what the offline replay of the fix predicted (exactly those 40 rows change, nothing else). None of my stop rules fired (changed is 40, no error line, `nulled=0`, no `is_bill_version` change).
* Your proof lines read right: the core pin `c359589b` and `openstates.__file__` under `/opt/openstates-core`. Your note that `BASELINE_BY_PRINT` does not import from `openstates.utils.version_ordering` is my mistake: the switch lives in `openstates/ddp_states/in.py` (not in `version_ordering`); the helper `file_print_number` is in `version_ordering`. If you want a second proof line, `grep -c BASELINE_BY_PRINT openstates/ddp_states/in.py` should print 1.

## One extra check I would like before the commit (read-only, small)
Please post the 40 document ids of the change list `/tmp/in-recompute-trial-20261214.txt` (ids only, no text), so I can check on my side that they are the same 40 as my backwards check (I expect exactly those, 36 bills).

## Not authorized
Part 2 or any write; any other state, `all`, a scrape, a relabel, a re-scrape, a restart, an update or rebuild of anything (the Indiana re-scrape for the vote keys is a separate go after the recompute). Voatz stays off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
