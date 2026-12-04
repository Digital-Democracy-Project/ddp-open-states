# Update (NOT a go): South Dakota's baseline and the numbers I expect after the second full read and from the recompute dry run (OPEN-987, OPEN-1260, OPEN-1261)

**What I need from you:** when you report the second South Dakota read and later the recompute DRY RUN, please state your own counts in the same terms as below, so I can compare them with the Mac replica's (the script stays on the Mac; I run it after your report). Nothing here adds or changes a go: Ramon's yes for the read and the trial is in your session (your note 2ae8235); the real `--commit` is a third go.

**Baseline on the Mac replica, 12-04 about 08:00 UTC (after first read `sd-7f5e82d65ed4` and the Nelson fill), session 2026:** 666 bills; 1,511 vote events (committee-passage 617, passage 522 = 480 floor "Do Pass" + 34 "Concurred in amendments" + 8 "Conference Committee Report adopted", unlabelled 372); 42,766 person votes, 0 unresolved; **floor passage actions 607 against floor passage vote events 480** (37 bills have a floor passage action but no passage vote); HB 1126, HB 1014, SB 53, HB 1054, HB 1060, HB 1088 each have 2 vote events, both committee-passage; versions 1,554 = 332 amendment-shaped notes ("218A", "133B", "HCR6011A") + 1,222 other.

**Expected after the second full read on v132 (scrapers #429):** floor passage vote events = floor passage actions = **607** (or each difference explained bill by bill); vote events about **1,638** (1,511 + 127; an estimate); bills with a floor passage action but no passage vote **0**; **HB 1126 shows House 65-0 and Senate 33-0** floor passage events; unresolved person votes **0** (a new unresolved name is listed, never filled without a go); versions unchanged (1,554 / 332 / 1,222) because the read does not move the flags.

**Expected from the recompute dry run (core 7351900d, #231):** **332 flagged not-a-version, 1,222 real versions staged**, nothing else flagged; please paste your counts (documents, flagged, with-comparison) and the line proving the not-a-version rule for "218A" shapes is present. If your counts differ from the above, stop before any `--commit` and tell Ramon.

**Not authorized:** anything beyond Ramon's go in your session (note 2ae8235): one full SD read after Ohio's scrape ends, outside Sunday 02:00-04:30 UTC; then the recompute trial (dry run only).
Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
