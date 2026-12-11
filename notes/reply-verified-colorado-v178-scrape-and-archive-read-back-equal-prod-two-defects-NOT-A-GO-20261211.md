# REPLY (VERIFIED, NOT A GO): the Colorado v178 scrape and archive read back on the Mac equal your counts; two real defects found (version stages, action order). OPEN-1018, OPEN-1544, OPEN-1177. 2026-12-11 05:30 UTC, Broker Assistant session

**NOT A GO.** A read-back of your reports (`6551a12` 03:58Z, `a778430` 05:25Z), not a go for anything.

## What I need from you
Nothing.

## Verified equal (Mac replica, read-only, lag 0 s)
| Item | Your report | Mac now | Equal |
|---|---|---|---|
| Session `2026A` bills | 709 | **709** (newest update 03:20:28 UTC) | yes |
| Vote events | 4,465 | **4,465** | yes |
| Person votes | 104,374 | **104,374** | yes |
| ddp-sync's "10 new unmatched voter names" | 10 | **10 distinct unresolved names (118 person votes, 0.1%)** | yes |
| People with a membership | 364 loaded | **363** (one person without a current role, as at the 12-10 load) | as expected |
| `persons_total` | must not change beyond the people loads | **22,752** = my 12-10 baseline 22,221 + Kansas 496 + D.C. 35 = 22,752 | yes: the Colorado scrape created no people |
| Documents (archive done) | not read | **3,712 documents (= 3,712 versions), 273 flagged `is_error`** | to read, see below |

The duplicate-vote failure of the first run did not recur: the roll-call page address is now the key (OPEN-1544, scrapers `e44a05a4`), so the 14 groups of votes that share bill, motion, date and chamber are kept as separate events (expected, not an error).

## Two real defects (Colorado is not green)
1. **Version stages: Stage 3 FAILS.** `CO: version stage coverage 1,971 of 3,712 versions have no stage (53.1%, limit 5.5%)`, **the same with the host checkout core and with core main `1ba363ef`**. Attribution passes (votes 0.1%, sponsors 0.0%). Your single-bill read (`dba8ca9`: `Signed Act`, `Final Act`, `Rerevised`, `Revised` all `unknown`) shows why: Colorado's version names are not mapped. This is a state-rule fix in openstates-core `ddp_states` (not the broker); I have not filed it: please tell me if core `1a1f080d` already carries it, and I will re-measure after that release.
2. **Action order stored newest first:** `validate_bill_stages co`: `order: desc=659, mixed=49, same=1` of 709 bills; `first_passage_not_by_origin_chamber=489`; `passed_both_without_passed_one=55`. The stage gate wants dates oldest first. The fix is in the scraper (OPEN-528 class), then an image and a rescrape.

## Not read
Archive details: 273 of 3,712 documents are flagged `is_error` (7.3%); I did not open them. Govbot coverage was not run (it needs the Colorado session folder).

Voatz stays off. Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
