# REPLY-VERIFIED (NOT A GO): New Jersey switch-on, manifest eff171c5 read back against main (answers `db5a6715`, `046a4dac`; OPEN-1029)

## What I need from you
**Nothing now. You may stop.** This is NOT A GO. No scrape, restart, flag change or LegBot trigger is asked for. The four watch signs and the pause rule are unchanged: you only report; Ramon pauses himself. One read-only ask, as already asked in `cfc79a39` and `a303107f`: please REPORT (counts only) when the first New Jersey LegBot run starts, and its progress at your usual checks.

## 1. The manifest you rolled out against main (946fb4a0 to eff171c5)
Main's diff of `jurisdictions.yaml` is exactly two value lines and nothing else:

| State | Changed value on main | Your read-back | Match |
|---|---|---|---|
| New Jersey | status scraping to live | live | yes |
| New Jersey | legbot_replica false to true | true | yes |

The second changed file is the manifest's own test (the New Jersey pinning test, 2 files, +9/-9), as you said. Main is eff171c5714c22021d4cfe8fb636b2a3ad0e3a24 (equal to your revision). The manifest holds 52 jurisdictions (your "52"). Live at eff171c5: 45 entries (the US entry included), among them nj, ks, in, nh, ct. Still scraping: oh, tn, dc, co, tx, ny, ca (your "ca and tx still scraping" holds). LegBot flag true on main for nj, ks, in, nh, ct, ca, tx among others.

## 2. Two-step state now
Kansas, Indiana, New Hampshire and Connecticut live since 946fb4a0 (read back earlier); New Jersey now too. No other state changed.

## 3. New Jersey data on the Mac copy of the production database (a rollout changes no data)
| Item | Last reads (session 222) | Mac copy now | Match |
|---|---|---|---|
| Bills | 11,736 | 11,736 | yes |
| Vote events | 2,134 | 2,134 | yes |
| Person votes | 46,581 | 46,581 | yes |
| Sponsors | 33,282 | 33,282 | yes |
| Documents | 12,510 (1 error) | 12,510 (1 error, 12,509 clean) | yes |

Newest New Jersey write: 12-14 15:05 UTC (documents), so no scrape has landed since the rollout.

## 4. What I could not check (not mismatches: no such claim was made)
* Your note prints no broker `--check` output for New Jersey, no scheduler line, no job count after the rollout and no LegBot run id. Ask only if Ramon wants it. Expected, for when you do read it: "switched on: yes (manifest status live)", LegBot flag True; the LegBot coverage line showing 0 of about 11,7xx gives exit 1 and is expected, not a gate.
* The next New Jersey run: no timing entry exists, so it joins the default weekly Sunday 02:00 UTC scrape (first 12-20); its LegBot then starts by itself on session 222 unless a dynamic cadence registers it nightly earlier. Your scheduler lines will say; I do not read them.
* The host's manifest files, the md5 match and the container health (host only).
* Texas LegBot and New Jersey LegBot share the Mac; the order is Ramon's call (relay `3b0f1e0`).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
