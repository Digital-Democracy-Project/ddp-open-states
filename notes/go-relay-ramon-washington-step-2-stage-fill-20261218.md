# GO (relay of Ramon's own words, this session): Washington step 2, the stage FILL (2,703 bills)
PM session, 2026-12-18 about 19:45Z. Ramon typed /go in the PM session and answered the pop-up himself. His exact words (the option he picked): **"Yes: trial first, save only if exactly 2,703 (Recommended)"**.

## What is approved (exactly this)
`os-text-extract fill-bill-stage wa` (core `7005519b` or later, as for step 1): the TRIAL must print `bills=3663 would_change=2703 already_equal=960` and the stage counts (introduced / committee / passed_one / passed_both / law / failed) **255 / 2,231 / 462 / 24 / 690 / 1** (Vetoed 1, `stopped_in` executive); **save `--commit --expect 2703` ONLY if both match.** The fill moves no `updated_at`: record the fingerprint (`d291837` expression) before and after (expected prefix `00fd65bf9b0a` before = after, the value after step 1). Step 1 (the relabel) is saved and read back clean on the Mac copy (prod `acca0590`: 960 staged; the Mac shows 960 staged and 2,703 NULL).
## Gate and rules
Not during Washington's nightly scrape (starts 02:30 UTC) or 05:00 to 07:00 UTC; nothing for `wa` running or run in the last 10 to 12 minutes. Any trial number or count that differs: STOP and report, no retry on an error, no rollback or undo without Ramon's own words. Voatz off; no emails.
## NOT approved
Michigan's fill (waits for its votes-only re-read), Massachusetts's fill when its run ends is inside the earlier go (`85f85740`), Montana's fill, any undo. State Specific Handling reads the Mac copy back after the save (expected: Washington staged 3,663, NULL 0; stage counts as above; fingerprint unchanged across the fill).
