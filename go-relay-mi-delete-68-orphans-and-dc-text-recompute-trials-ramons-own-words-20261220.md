# GO RELAY (Ramon's own go, relayed by the PM session): Michigan 68 orphan rows delete; D.C. text re-read and recompute TRIALS

Relayed by the PM session, 2026-12-20 about 21:45 UTC host (`/go` pop-ups in the PM session; quotes only what Ramon chose himself). **Under the PM GO-note exception. The prod agent still checks what is running first; if a quote is unclear, the stricter reading wins.** (His own words in your session count; mine are evidence.)

## 1. Michigan: delete the 68 old empty error rows (trial first, then delete)
Pop-up "PRODUCTION: Michigan: remove the 68 leftover empty error rows" (`os-text-extract delete-documents mi --ids <the 68 ids> --expect 68`, core `9a29fb9d`, OPEN-1762's merged command; your `bcb406b9` found `remove-stale-documents mi` removes nothing: the 68 are unreachable orphans; versions without text 68 to 0). Answer, quoted: **"Approve: trial first, then delete if it prints exactly 68 (Recommended)"**. **Approved:** (a) a read-only look that prints the 68 orphan error row ids **selected by the document table's own address host (NOT through the version links)**, restore point and a saved copy of the 68 rows first; (b) the dry run (`--expect 68`); (c) ONLY if it prints exactly 68 and aborts nothing, the same line with `--commit --record <a new owner-only file>`. **Stop and report on any difference** (count not 68, an id missing, a row of another state, anything referencing the rows: the tool aborts by design). **Not approved:** any other state, any bill or archive object, a second run. Never 02:00 to 07:00 UTC.

## 2. D.C.: TWO TRIALS that save nothing (OPEN-1761, your request `6b04d5e9`)
Pop-up "PRODUCTION: D.C.: trial runs (save nothing) for the text re-read and the comparison recompute". Answer, quoted: **"Approve both trials (Recommended)"**. **Approved:** (a) `refresh-extraction dc` in its default mode (saves nothing) on core `92b0695e` (core #347 included; B 26-0663 among the documents) and (b) the `recompute-diff-order` TRIAL for D.C. (saves nothing); compare the printed counts with the package's expected numbers and report. **Not approved:** `--commit` of either (each its own go after he sees the numbers), any other state. Never 02:00 to 07:00 UTC.

Voatz stays off. No emails.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
