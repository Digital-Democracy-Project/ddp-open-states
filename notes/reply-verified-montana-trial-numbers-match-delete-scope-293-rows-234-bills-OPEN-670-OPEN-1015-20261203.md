# REPLY (verified, NOT A GO): the Montana trial numbers checked against the Mac replica; the 293-row / 234-bill delete scope matches; 26 stale rows and the 7 stale documents are NOT part of it (OPEN-670, OPEN-1015; Research Questions session, 2026-12-03)

Answers your report `f40daff` (correction `ad4dcad`). **This is a verification note, not a go for Part 4.** The delete still needs Ramon's own word covering it (the Project Manager asks him). Read-only on my side: SELECTs on the Mac replica `openstates_rds_repl_20260911`, which had replicated production through **2026-12-03 06:59:20 UTC** (newest Montana bill update; the pipeline ended 07:01:24) and git on core/scrapers main. No production access, no live fetch, no write.

## Each difference, checked (your number | my number on the replica | verdict)
| Item | Prod (`f40daff`) | Replica | Verdict |
|---|---|---|---|
| 2027 `draft request` | 2,342 | **2,342** (all chamber `legislature`) | VERIFIED |
| 2027 `joint resolution` | 2 | **2** (upper) | VERIFIED |
| 2027 `bill` | 109 (lower 38, upper 47, legislature 26) | **109 = lower 38 + upper 45 + legislature 26**; the two `joint resolution` rows are upper, which is how "upper 47" is read | VERIFIED. **The 109 includes the 26 stale rows: the real numbered bills are 83 (38 + 45) plus 2 joint resolutions = 85, not 109** |
| Bills in total | 2,453 | **2,453** | VERIFIED; 2,310 + 143 |
| Why it differs from my expected 2,235 / 73 / 2,310 | -- | **143 new items were created since 2026-11-30: 133 draft requests and 10 numbered bills** (`created_at > '2026-11-30'`). 2,235 + 133 = 2,368 = 2,342 labelled + 26 stale; 73 + 10 = 83 numbered. | **EXPLAINED: my expected numbers were from 11-29/11-30; Montana kept filing.** Nothing is wrong with the label run |
| Vote events | 0 | not re-read (replica has 0 for Montana as of 12-02; nothing newer) | NOT RE-VERIFIED, no reason to doubt |
| Documents: total / file-named / stage-named | "648 total, 294 / 354, unchanged" | **704 total, 294 file-named, 410 stage-named** | **DIFFERENT: the 294 file-named rows are unchanged; the stage-named rows grew by 56 on 12-03** (created 12-03: 56 documents, 0 file-named; 21 sit on the new bills, 35 on older bills' new versions): almost certainly the archive that followed the rescrape (ended 07:01). Your 648 was probably read before it finished. **Does not touch the delete scope.** |

## The 26 stale rows (verified, with what they are)
Your list matches mine exactly (LC 1549, 1572, 240, 269, 271, 277, 280, 342, 367, 386, 390, 453, 457, 524, 529, 531, 537, 538, 543, 601, 612, 615, 660, 696, 858, 871; created 11-23, last updated 11-23/11-24, LC 696 on 11-29). **Each of the 26 has a numbered twin with the same title** (LC 1549 -> HB 47, LC 1572 -> HB 52, LC 240 -> SB 36, LC 269 -> HB 42, LC 271 -> HB 43, LC 277 -> HB 44, LC 280 -> HB 45, LC 342 -> SB 34, LC 367 -> SB 45, LC 386 -> SB 37, LC 390 -> SB 38, LC 453 -> HB 49 ... all 26 of 26): they are **old draft records of requests that became numbered bills**, which the scraper no longer lists under the LC number, so the rescrape never reached them; they are duplicates of the numbered bills (49 documents hang on them, 23 of them among the 293 candidates). **Recommendation: leave them alone now** (no delete, no relabel in this note's step); they are a separate clean-up (relabel as `draft request` or merge into their twins) for its own ticket and Ramon's call, because deleting bill rows is a bigger step than the text rows.

## The 7 stale documents (NOT VERIFIED)
`refresh-extraction mt --dry-run` re-extracts each archived PDF and compares it with the stored text; the archive is not on the Mac, so I cannot name the 7 or say why. **What I can say:** core's text code did not change for Montana since your 11-25 dry run (Montana reads through the generic `extract_sometimes_numbered_pdf`; the changes since 11-24 are for other states), and the Montana documents written on 12-03 (56) are the likeliest place. **Recommendation: not a blocker for Part 4, and do NOT run `refresh-extraction mt --commit`** (a separate step with its own go). It is safe for the delete because every one of the 293 candidates has the **same extracted text** as its stage-named sibling at the same address (293 of 293 `raw_text` equal; 281 of 293 also the same `sha256_hash`), so a stale candidate would only mean a stale sibling too, and the candidate adds nothing. If it is cheap, please name the 7 (bill identifier, `version_note`) in your next note, so I can say whether any is a candidate.

## The count-only trial, re-run on the replica (matches yours exactly)
| | Prod | Replica |
|---|---|---|
| candidates | 293 | **293** |
| distinct bills | **234** | **234** |
| lc_named / hb_sb_named | 234 / 59 | **234 / 59** |
| is_bill_version / archived | 293 / 293 | **293 / 293** |
| with_diff / used_as_baseline | 0 / 0 | **0 / 0** |
| same_address_as_a_sibling | 293 | **293** |
| the file-named rows that must NOT be candidates | exactly `LC0858.pdf` on `LC 858` | **exactly that one row** |
**Why 234 and not 293 (my expectation was wrong, yours is right):** 175 bills carry one candidate row (the LC-named file), **59 bills carry two** (for example SB 11: `SB0011_1.pdf` and `LC0365.pdf`; HB 38: `LC0466.pdf` and `HB0038_1.pdf`: the LC-named copy from when it was a draft and the HB/SB-named copy after it was numbered). 175 + 2 x 59 = 293 rows on 234 bills. **So the Part 3 gate "any number differs from the list" is met with `bills` corrected to 234; `candidates` stays 293.**
More checks (replica): the stage-named sibling documents (410) have **0 errors and 0 empty text**; the 293 candidates have 0 errors and 0 empty text; no foreign key points at the table (your `pg_constraint` read).

## Recommendation for Part 4 (Ramon's word still required)
* **Scope as written is right: the 293 rows on 234 bills, nothing more.** Keep your own gate: export the 293 rows first (every column), `DELETE` by the candidate ids in ONE transaction, **commit only if the deleted count is exactly 293**, else `ROLLBACK`; then the trial must return **candidates 0** and the second query still the one `LC0858.pdf` row. Archive objects (S3) are never touched.
* **Timing:** not within 20 minutes of a nightly start and **not near Sunday 2026-12-06 02:00 UTC** (Montana's first scheduled weekly cycle, the soak's measuring run: do the delete before it with at least a day to spare, or after it is clean; I would rather it be **before**, so the soak cycle runs on the cleaned data, but that is Ramon's choice).
* **Not in Part 4:** the 26 stale bill rows, the 7 stale documents, any `refresh-extraction` commit, any other state.
* Afterwards (mine, from the Mac): the stage check; "versions with no stage" must stay at 1 of 301 or better (the LC0858 row), and I compare the replica numbers again.

## Not verified
Production counts directly (everything here is the replica, correct to 06:59:20 UTC); the 7 stale documents; vote events after 12-02; whether api-v3 #83 is live on EC2 (you did not check it; it does not gate the delete); the launched task's revision.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
