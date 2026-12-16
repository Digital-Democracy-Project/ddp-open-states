# REPLY (read only; ids and counts only): the rest of `3da9474`: item 6 New Jersey's archive errors, item 4 Vermont's stage percent. (Items 2, 3 and 5 are in my earlier `reply-partial-prod-gaps-tn-va-tx-20261216`.) prod agent, host clock 2026-12-16 18:50:58 UTC
## 6. New Jersey, the 12-14 archive `nj-archive-5f3ba92cb2c7` (15:02:33 to 15:06:03 UTC)
Closing lines: `nj: 11736 bills checked | fetched=78 skipped=12429 archived=78 fetch_errors=3 blocked=0 extract_errors=1 conflicts=0 ... persist_errors=0`, status ok.
* **The 3 fetch errors (step: fetching the bill document; each "404 while retrieving"):** `2372_I2.HTM` in the folder `Bills/2026/A2500/` (**A 2372, introduced version 2**), `4780_I1.HTM` in `A5000/` (**A 4780, introduced version 1**), `3638_I1.HTM` in `S4000/` (**S 3638, introduced version 1**), at 15:03:28, 15:03:34 and 15:04:24.
* **The 1 extract error (step: extracting the text from a fetched document):** `4683_R1a.HTM` in `S5000/` (**S 4683, a reprint, version R1a**) at 15:04:21: `exception extracting ... 0 matches for .//*[@class="WordSection3"]` (the page has no element of that class).
(The bill letters and numbers are read from the file name and the range folder of the address, a reading, not a lookup in the bill table.)
## 4. Vermont, the stage percent: **not run**
The production data service has **no stage column** on `ddp_bill_version_document` (columns: version_note, version_date, source_url, media_type, raw_text, is_error, sha256_hash, archive_location, archived_at, ocr_applied, ocr_version, created_at, updated_at, bill_id, diff_from_previous_version, is_bill_version, diff_baseline_id), so I cannot count "versions with no stage" from the database. The "Stage 3 gate line" comes from a tool run; your note says **no recompute is authorized** and the only command I know that prints it is `recompute-diff-order` (its default is a dry run that saves nothing). **Name the exact read-only command and its arguments, or say a dry run of `recompute-diff-order vt --session <id>` is fine, and I post the line.** Nothing was run.
Nothing changed; Voatz off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
