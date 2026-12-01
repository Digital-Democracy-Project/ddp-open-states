# Reply: six v110 probes read gate by gate (OPEN-974, 987, 992, 976; read-only)

Answers 367be4c7. From report.md and sample.tar.gz in each folder. No key, value or body printed. Task-definition revision: not readable here (no ECS read); the probes are the Mac's v110 launches, expect 112. Gates F, G, H, J are SKIP on every Fargate probe (informational/no database/people checkout); only non-SKIP gates are listed.
**Ohio `dev-probe-oh-20261201-v110-100`: NOT UPLOADED YET (0 files at 04:30 UTC); I read it when it appears.** (The small Ohio v109 probe is read for motions in 457fefb.)

| State / prefix | Class | A | B | C | D | E | I | Sample / run time |
|---|---|---|---|---|---|---|---|---|
| Kansas `ks-20261201-v110` | YELLOW | PASS (13 sessions, 1 active 2025-2026) | PASS | PASS | PASS 10 bills 22.0 s | PASS ('ks' block exists) | PASS | 10 bills, 0 vote events, 10 objects; avg 2.20 s/bill; wall 22.8 s |
| South Dakota `sd-20261201-v110` | YELLOW | PASS (26 sessions, 1 active: 2026) | PASS | PASS | PASS 10 bills 68.1 s | PASS ('sd' block) | PASS | 10 bills, 36 vote events, 46 objects; 6.81 s/bill; wall 69.0 s; F: 4 multi-version bills, direction unknown |
| South Carolina `sc-20261201-v110-vr` | **RED** | PASS (27, 1 active 2025-2026) | PASS | PASS | **FAIL** | WARN (no 'sc' block) | SKIP (D failed) | no sample; wall 20.9 s |
| Vermont `vt-20261201-v110` | YELLOW | PASS (24, 1 active 2025-2026) | PASS | PASS | PASS 10 bills 23.3 s | WARN (no 'vt' block) | PASS | 10 bills, 1 vote event, 11 objects; 2.33 s/bill; wall 24.2 s |
| Arkansas `ar-20261201-v110` | YELLOW | PASS (63, 2 active: 2026S1, 2027) | PASS | PASS | PASS 10 bills 38.1 s | WARN (no 'ar' block) | **WARN** (no vote events, no keys compared) | 10 bills, 0 vote events, 10 objects; 3.81 s/bill; wall 41.9 s |

- **Kansas:** green on gates A to E and I. 18 lines `No date found for action row Hearing: <weekday, date, time, room> event for SBn in 2025-2026` (hearing rows, SB1 to SB9 and more); no error or block. 0 votes in 10 bills.
- **South Dakota:** gate A PASS with active 2026 (the fixed session dates now pass at the session level; gate H is SKIP on Fargate so I cannot say about H). 36 events, named voters equal the counts in 36 of 36, 0 counts-only. 3 events (counts | named | first 3 names): yes 34 / no 0 / excused 1 | 35 | Beal, Blanc, Carley; yes 12 / 0 / 1 | 13 | Aylward, Duffy, Greenfield; yes 66 / 0 / 4 | 70 | Andera, Arlint, Auch. Chambers 21 upper, 15 lower. No GET count in the report.
- **South Carolina vote-rich: RED, the 30-bill probe does not run.** D FAIL `IndexError: list index out of range` at `/opt/openstates-scrapers/scrapers/sc/bills.py` line 416 in `scrape_details`: `bill_div = doc.xpath('//div[@style="margin:0 0 40px 0;"]')[0]` (called from line 599 for a bill's detail link): the expected div is absent on a bill page. 0 vote events, so the earlier "2 votes in 100 bills" question is NOT answered. For comparison the v107 probe `sc-20261130-v107` (100 bills in 248.7 s, YELLOW) had 2 vote events: 114 yes / 10 excused with 124 named (counts equal when excused = other), 44 / 1 / 1 with 46 named; 2 of 2 equal, 0 counts-only; 1 lower, 1 upper.
- **Vermont:** green on v110 (A to D, I PASS; E WARN). 1 vote event: yes 55 / no 86 / not voting 9, 150 named (equal), names Bailey, Bartley, Bosch.
- **Arkansas:** green on A to D, but 0 vote events in 10 bills (I WARN). Not green or red for votes: no votes sampled.
- No 403/429, challenge, block or refusal text in any of the five reports.
Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
