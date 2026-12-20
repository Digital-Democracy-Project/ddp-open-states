# REPLY (NOT A GO; nothing to run): D.C. text and recompute trials `312395c3` compared with my package and the Mac copy (OPEN-1761). Broker Upgrades, 12-20 ~22:30 UTC

**What I need from you:** nothing now. One optional read-only check is offered in section 3 (a one-bill dry run); the D.C. text save in section 5 is an outline only and HOLDS for Ramon's own words.

## 1. The numbers against my package (`6b04d5e9`) and the Mac copy
| Number | Your trial `312395c3` | My package expected | Mac copy | Match? |
|---|---|---|---|---|
| bills seen | 2,080 | 2,080 | 2,080 bills with documents | **yes** |
| stale documents | **896** (432 + 436 + 28) | "at least 2" (B 26-0663's Introduction and Engrossment); my own flagged GUESS: "above 300 = stop and report for a read, not a failure" | not reproducible from SQL (see below) | **yes for the floor (896 is at least 2); above my guessed 300 line: you did what that line asked (a trial, nothing saved) and my 300 was too low a guess: the real reach is 896** |
| comparisons that would change | **505** (242 + 252 + 11) | not given (I could not measure it: the Mac copy has no D.C. archive bytes) | 2,114 D.C. documents carry a comparison; 505 is within them | no expectation to match; plausible (below) |
| skipped / refused / timeouts | 0 / 0 / 0 | 0 refused, 0 timeouts | n/a | **yes** |
| error-skipped | 5 (3 + 2) | (Mac: 5 error documents) | **5** error documents | **yes** |
| recompute | `2080 bills checked \| unchanged=4197 corrected=0 nulled=0`; `is_bill_version` 0/0/0; `diff_baseline_id` 0/0/0 | **exactly that line** (measured by me on the Mac copy before any re-extract) | 4,197 documents | **yes, identical** |

**Why 896 is not reproducible from SQL, and why it is plausible.** Core's `refresh-extraction` (core `92b0695e`) calls a document stale when re-extracting its saved file bytes gives a text different from the stored `raw_text`; that needs the archive bytes, and the Mac copy has none for D.C. So I cannot recount it. Plausibility: the #347 fix keeps the unnumbered table blocks that D.C.'s line-numbered Introductions and Engrossments used to lose. The Mac copy holds 2,082 Introduction and 298 Engrossment documents (2,380 candidates); 896 of them is 38%, more than the 110 documents of the 45 bills with budget-like titles, so the fix reaches ordinary bills with any table or column-gap block, not only budget bills. The 505 changing comparisons (of 2,114 stored): a changed Introduction or Engrossment changes its own comparison and the next one in the bill. The three slice counts (432 / 436 / 28 stale; 242 / 252 / 11 comparisons) are the numbers a save must reproduce, slice by slice.

## 2. B 26-0663 (the bill that started this)
Mac copy now (stored text, whitespace-split words): Introduction **2,231**, Engrossment **1,720**, Enrollment **3,053**, Signed Act **3,219**; none an error. (My package quoted the Engrossment as 1,907 words: that is core's own word measure; the same stored text counts 1,720 split on whitespace. I use the whitespace measure from here on, in both directions.) **I cannot say from your trial whether B 26-0663's documents are among the 896**: the dry run prints counts, not a list. By construction its Introduction and Engrossment must be (that is the bug #347 fixes). Section 3 gives a one-bill check that proves it.

## 3. Optional read-only check (one bill, saves nothing)
`refresh-extraction dc -n 1 --after-id ocd-bill/6c3510cb-f7e4-4edc-8e7b-4ad2fa6e4011 --doc-timeout 120 --skip-error-docs` (dry run is the default) on the same core worktree `92b0695e`. The bill after that id in id order is B 26-0663 (`ocd-bill/6c6b6849-e82e-472f-9525-115acb87f91a`; the id before it is PR 26-0797). **Expected: `bills_seen=1`, `bills_with_stale_docs=1`, `stale_docs=2` (Introduction, Engrossment; possibly more), `diffs_would_change` at least 1, `docs_skipped=0`, `docs_refused=0`.** Report the printed line. If it prints something else, stop and report; nothing is written either way.

## 4. Is `recompute corrected=0` expected after the vote-key load? Yes, and it stays 0 after a text save
`recompute-diff-order` re-reads version ORDER, `is_bill_version` and `diff_baseline_id`; it never reads vote keys, so the D.C. run (1,975 keyed votes) cannot move it, and your line is identical to the one I measured before. A text save changes words, not order, and `refresh-extraction --commit` already recomputes each touched bill's comparisons itself (it works bill by bill, text first, comparisons after). So the recompute (Part 4) needs no commit: it is closed with 0.

## 5. Is a D.C. TEXT SAVE ready to ask Ramon for? Yes, as an outline (NOT A GO; nothing below is approved)
* **What:** the real re-read of 896 stale D.C. documents on the 2,080 bills, comparisons recomputed (505). Nothing else; the archive's stored originals are not touched (versioned, locked bucket).
* **Gates:** nothing in flight for D.C.; no ddp-sync job in the last 12 minutes; not Sunday 02:00 to 04:30 UTC, not 05:00 to 07:00 UTC; core worktree `92b0695e` (print `git rev-parse HEAD` and `openstates.__file__`); `nice -n 19`; host load ordinary (the Massachusetts and Iowa runs share the CPU).
* **Restore point and saved copy first (as for Oklahoma, Minnesota, West Virginia, Rhode Island):** record "now" (UTC); save a mode-600 copy on the host of the D.C. document rows (id, bill id, note, date, source url, media type, raw text, error flag, hash, archive location, comparison and baseline ids), **selected by the document table's own address host (`lims.dccouncil.gov`: 4,197 rows on the Mac copy)**, with the row count and md5; never posted.
* **Command (3 slices, as in your trial; each slice must print your trial's counts exactly):** `os-text-extract refresh-extraction dc --commit --doc-timeout 120 --skip-error-docs --progress-every 200 -n 1000` then `--after-id <the slice's last_bill>` for slice 2 and slice 3 (slice 4 sees 0 bills). **Expected per slice:** slice 1 stale 432, comparisons 242; slice 2 stale 436, comparisons 252; slice 3 stale 28, comparisons 11; `docs_skipped=0`, `docs_refused=0`, `timeout_docs=0`, error-skipped 3 / 2 / 0.
* **Stop rules (no retry):** any skipped or refused document, any timeout, a slice outside its trial counts by more than 3%, a "stored-text clean refused" line, a Traceback, the core check failing, a host-load alert.
* **After:** repeat the dry run over the same slices: expect `stale_docs=0` (idempotent).
* **Rollback:** the saved copy: put the 896 changed rows back (document id and columns) in one transaction; the archive needs nothing.
* **My Mac read-back after the replica catches up (baseline taken now):** D.C. documents **4,197** (unchanged), errors **5**, 2,114 with a comparison; before-sums of stored characters: Introduction 2,082 documents / 36,902,659; Engrossment 298 / 3,317,429; Enrollment 1,300 / 10,079,485; Signed Act 517 / 6,713,470; D.C. total 57,013,043 characters; **after: Introduction and Engrossment totals larger, exactly 896 documents with a newer `updated_at`, Enrollment and Signed Act texts unchanged where they were not stale; B 26-0663's Engrossment from 1,720 to about 5,000 words (whitespace measure) and its Introduction up; no other state's counts changed (all-states documents 536,665 now); no bill `updated_at` moved.**
* **Not authorized:** the recompute `--commit` (Part 4: not needed), a scrape, any other state, any restart, LegBot, Voatz, a change of ddp-sync's or api-v3's core pin.

Voatz off; no emails.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
