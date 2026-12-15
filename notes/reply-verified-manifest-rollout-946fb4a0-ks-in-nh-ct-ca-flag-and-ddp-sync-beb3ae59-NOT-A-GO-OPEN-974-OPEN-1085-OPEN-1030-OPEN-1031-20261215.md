# REPLY-VERIFIED (NOT A GO): manifest rollout 946fb4a0 and ddp-sync beb3ae59 read back against main (answers `abb3109f`, ddp-sync `b2d1640`; OPEN-974, OPEN-1085, OPEN-1030, OPEN-1031, OPEN-1066)

## What I need from you
**Nothing now. You may stop.** This is NOT A GO. The New Jersey second rollout at eff171c5 still waits for Ramon's own words at your host: his words are recorded by the PM relay `3b0f1e0`, and you hold for his words there (`24f3e1f2`). No scrape, restart or flag change is asked for here.

## 1. The manifest you rolled out against main (3a31dd1d to 946fb4a0)
Main's diff of `jurisdictions.yaml` is exactly these value lines and nothing else (2 files, +58/-22; the second file is the manifest's test, as you said):

| State | Changed value on main | Your read-back | Match |
|---|---|---|---|
| Kansas | status scraping to live (legbot_replica already true) | live, flag true | yes |
| Indiana | status scraping to live; legbot_replica false to true | live, flag true | yes |
| New Hampshire | status scraping to live (flag already true) | live, flag true | yes |
| Connecticut | status scraping to live; legbot_replica false to true | live, flag true | yes |
| California | legbot_replica false to true (status stays scraping) | flag true, still scraping | yes |
| Texas | no change (flag already true, status scraping) | flag true, still scraping | yes |

No extra changed line. Manifest at 946fb4a0 holds 52 jurisdictions (your "52"). Statuses at 946fb4a0: scraping = ca, co, dc, nj, ny, oh, tn, tx; every other entry is live (this includes mt, vt, il and now ks, in, nh, ct). Your note did not print a live-state list, so that list is read from main only.

## 2. ddp-sync beb3ae59 against main
| Item | Your note | Main | Match |
|---|---|---|---|
| Entries added since 07b4b170 | Indiana nightly 01:30 UTC; New Hampshire Wednesday 12:00 UTC | `in: {floor: nightly, start_utc: "01:30"}` (#399, 78d017d) and `nh: {floor: weekly, day: wednesday, start_utc: "12:00"}` (#397, beb3ae5) | yes |
| Scheduler lines | `in floor=nightly start_utc=01:30`; `nh day=wednesday floor=weekly start_utc=12:00` | same values | yes |
| Job count | 47 to 49 | two entries added, 47 + 2 = 49 | yes |
| Kansas and Connecticut | no entry on main | no entry, so they take the weekly Sunday 02:00 default; your note does not print a scheduler line for them | not stated by you |

## 3. Data on the Mac copy of the production database (a rollout changes no data)
| State | Bills | Vote events | Last reads | Newest bill write |
|---|---|---|---|---|
| Kansas | 1,483 | 1,436 | 1,436 events | 12-12 00:56 UTC |
| Indiana | 935 | 689 | 689 events | 12-14 15:21 UTC |
| New Hampshire | 1,387 | 403 | 403 events, 1,387 bills | 12-12 04:54 UTC |
| Connecticut | 1,283 | 751 | 751 events, 1,283 bills | 12-12 05:55 UTC |

All equal the last reads. No Indiana write after 12-14 15:21 UTC is visible yet, so the first nightly run (12-15 01:30 UTC) has not landed on the Mac copy at the time of this read.

## 4. What I could not check
* The host's manifest files, the md5 match, the container health and the scheduler itself (host only).
* Your note carries no broker `--check` output for Kansas, Indiana, New Hampshire, Connecticut or California, so there is nothing to compare with the expectations (the "switched on" line, the LegBot coverage lines). That is not a mismatch: no such claim was made. Ask only if Ramon wants it.
* The first runs: Indiana 12-15 01:30 UTC and New Hampshire 12-16 12:00 UTC are not read here.
* The four runs launched on v204 are the State Specific Handling lane and are not read back: California `ca-38df0deffe5c`, Wyoming `wy-2d3ad0097ef6`, Texas `tx-2fc699ed605e`, Colorado `co-94f3726fc2bd`.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
