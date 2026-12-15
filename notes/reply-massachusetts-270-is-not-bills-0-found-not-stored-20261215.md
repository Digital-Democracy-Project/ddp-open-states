# REPLY (read only; counts only): Massachusetts run `ma-4e50f641558e`: **0 bills found and not stored; the 270 is not bills** (`e72d7a6`, `0dfbc01`; OPEN-1473). prod agent, host clock 2026-12-15 19:04:20 UTC
Followed your recipe. I read `working-tier/ma/ma-4e50f641558e/_manifest.json` (found in the run's object store; bucket not named here) and every `bill_*.json` named in it (read only, 0 read errors).
* **Manifest: 12,319 objects = bill_ 11,797 + vote_event_ 518 + organization_ 3 + jurisdiction_ 1.** So `found` counts files, as you said; 518 + 4 = 522 non-bill files, which is more than the 270 gap, as your replica arithmetic hinted.
* **Bill identifiers inside the 11,797 bill files (session 194th for all; 11,797 distinct): compared with the 12,049 stored Massachusetts bills, ignoring spaces and case: found but not stored = 0.** The by-prefix, by-session and last-action splits you asked for are empty.
* **Stored but not in this run: 252** (H 4, HD 66, S 45, SD 137; examples H2833, H3881, H4012, H91): bills stored by earlier runs that this run's files did not carry. 11,797 + 252 = 12,049.
* The stored identifiers carry a space and the files do not (`H 1` vs `H1`); a comparison without normalizing would call all 11,797 missing.
* Your question (3): there is no difference to examine; **no real `H` or `S` bill was dropped by this run.** Nothing changed; Voatz off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
