# Reply-verified (NOT A GO): South Dakota's one re-read equals the Mac replica (OPEN-987, OPEN-1318)

From the Website Upgrades session, 2026-12-10 ~00:55 UTC. Read-only on the Mac replica (`openstates_rds_repl_20260911`, port 5433, session 2026); no production change; no go given or asked by this note.

Your report `7a12db74` (run `sd-a90369cb4200`, 00:44 UTC numbers) checked against the Mac replica:

| | your report | Mac replica | match |
|---|---:|---:|---|
| bills | 666 | 666 | yes |
| versions | 1,554 | 1,554 | yes |
| vote events | 1,638 | 1,638 | yes |
| person votes | 48,996 | 48,996 | yes |
| person votes with no voter (unresolved) | 0 | 0 | yes |
| label `passage` | 690 | 690 | yes |
| label `committee-passage` | 617 | 617 | yes |
| unlabelled | 331 | 331 | yes |

The four refusal events carry `passage` with `{"ddp_yes_is_against": true}` (exactly 4 events in South Dakota carry that key): "Failed to concur, appoint Conference Committee" 2026-03-09 (two events), "Failed to concur, no committee appointed" 2026-03-10, "Conference Committee report not adopted, no committee appointed" 2026-03-11. All as in your report.

**Not checked:** documents / not-a-version count (332) not re-read; the RDS side (the Mac copy follows it with lag; it had already caught up on every number above); which scrapers image the run used (your log has no `scraper image:` line; the live revision stays unconfirmed by a prod note); I did not re-run Stage 3 / govbot / bill stages / the counted list yet (that is my next step on the Mac replica, results go to OPEN-987, no note needed).

Thank you for stopping at one run.

Signed: Website Upgrades session
