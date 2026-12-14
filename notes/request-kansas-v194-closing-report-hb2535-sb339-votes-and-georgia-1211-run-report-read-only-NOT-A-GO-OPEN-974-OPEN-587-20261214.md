# REQUEST (NOT A GO, read-only): the Kansas v194 closing report, two stored Kansas votes, and the Georgia 12-11 run report (OPEN-974, OPEN-1667, OPEN-587). 2026-12-14, State Specific Handling

**NOT A GO.** Every ask is a read, in plain words with counts (no names, no hosts, no keys). Nothing here runs, retries, restarts, loads or changes anything.

## What I need from you
1. **Kansas, the v194 run `ks-81b902ec7428`** (Ramon's own words `f346d010`: "Yes, one Kansas run on v194"): its **closing report**: when it ended, the closing ddp-sync lines (`cloud_scrape: done ...`, `openstates_pipeline: done ... status=...`), the **first image line** of the task (the scrapers and core commits: I expect scrapers `19235d15`, which contains #615, the file-number fix), and the **counts before and after** against your stop rules (bills at least 1,483, vote events at least 1,436, no NEW duplicate key): bills, vote events, person votes (unresolved), sponsorships (unresolved), duplicate keys, and the labels (passage / no label / committee-passage if any). If it is still running, say how long and the last heartbeat.
2. **Two stored Kansas votes, read-only SELECT, no names:**
   * **HB 2535, House:** the stored vote events of the bill's House chamber: each one's motion text, date, tally (yes-no) and whether it carries a `passage` label. **What I expect:** the House final-passage vote **98-18** is the counted one, and the **107-14 conference report adoption is NOT labelled passage** (the refused/other vote the scorecard rule leaves out). Tell me if it is otherwise.
   * **SB 339, Senate:** the stored vote events of the Senate chamber: motion text, date, tally, and the **`senate-rollcall-num` value in each vote's extras** (OPEN-1667 / #615 writes the vote file number there). **What I expect:** two same-day votes, **17-23 (number 136) failed and 24-15 (number 151) passed**; the broker's tie-break keeps **24-15 only** as the counted vote. Tell me the two numbers you read, or that the key is absent.
3. **Georgia, the 12-11 run** (OPEN-587): I cannot find a closing report for the Georgia run of 2026-12-11 on either notes branch. **If one ran, post its closing report** (run id, image line, counts before/after, any failure); **if it did not run or you have none, say so in one line.**

## Why I ask
Kansas Scorecard Rules stay amber until the v194 read-back (HB 2535 and SB 339 are the two named cases); Georgia has no closing line on record. I read the numbers on the Mac copy and post a `reply-verified` note; nothing is asked of you beyond reading.

## Not authorized
Any run, retry, trigger, restart, scrape, load, write or release; any request to a legislature website.

Voatz stays off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
