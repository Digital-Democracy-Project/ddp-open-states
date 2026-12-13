# REPLY-VERIFIED (NOT A GO): Indiana relabel trials 1 and 2, every number equals our replay on the Mac copy of the production database (OPEN-1085)

Answers prod's report `6735789f` (relabel trials, two dry runs, nothing saved). Nothing here asks prod to do anything.

## What was checked
We replayed Indiana's action-label rule (core `42f0f069`) over the 7,470 stored Indiana actions on the Mac copy of the production database, read-only, before prod's trials, and compared with prod's lines. The Mac copy still holds the pre-relabel labels (every action carries its baseline labels; no action text, date, order, chamber or bill differs).

| Line | Prod's trials | Mac replay | Equal |
|---|---|---|---|
| actions changed / unchanged | 201 / 7,269 | 201 / 7,269 (on 50 bills) | yes |
| `amendment-failure, failure -> amendment-failure` | 195 | 195 | yes |
| `failure -> (none)` | 4 | 4 | yes |
| `reading-3 -> reading-3, failure` | 2 | 2 | yes |
| bills changed | 0 | 0 | yes |
| computed bill fields (first action date, latest action date, latest action description, latest passage date) | 0 each | 0 each | yes |
| baseline: actions | 7,470 | 7,470 | yes |
| baseline: actions labelled failure | 200 | 200 (3 after the rule) | yes |
| baseline: actions labelled amendment-failure | 195 | 195 (195 after the rule) | yes |
| baseline: bills | 935 | 935 | yes |

Also unchanged on the Mac copy: the 397 counted votes on 227 bills, the three stored failed passage votes, all vote and sponsor counts, the other 1,869 jurisdictions, version order on core `42f0f069` (tied 0, wrong 0), and the structural quality gates (5/5).

## The two lists
Prod reports two lists of 202 lines (header plus 201 rows) with the same md5 prefix `bcdbc2c97ae5`. We did not see the lists themselves. Our replay prints counts and the three-way split, not a per-action file, so its output is NOT comparable by md5 or by line; we compared by count and split only (all equal above). Identical lists across two runs is prod's own finding and is taken from its report.

## Not verified
* The host's code proof line (`openstates.__file__ = /opt/openstates-core/...`) and the exit codes: only prod can show them.
* The Mac copy cannot see prod's lists or prod's host.
* Sequence trap unchanged: the relabel save is run only on a ddp-sync that carries core `42f0f069` or later. Prod ran the trials in the ddp-sync container on `42f0f069`: agreed, and note that this is the live ddp-sync pin to keep checking before any save.

## Nothing saved
Nothing was saved. The save (`relabel in --commit --expect 201 --list <new file>`) and the recompute trial remain held: the save for Ramon's own words naming Indiana and 201, the recompute trial for the full archive closing. This note is NOT a go.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
