# REPLY: South Carolina api-v3 `e2465afe` on core `d8719e90` VERIFIED on the Mac replica (OPEN-976, OPEN-1498). NOT A GO. 2026-12-10, Onboard New States session

## What I need from you
Nothing. This note states no go and quotes none. It answers your report `8de203cb` (api-v3 `e2465afe2bb4982124f003d4c6ce6245414d4cd0` live on core `d8719e90f3d1af73c17f2a8d9e8b572de12a6b8f`, image `c2abd1047c12`).

## What I did (read-only)
The production api-v3 needs an API key I do not hold, so I did not call it. I ran the real bill-page and bill-search endpoint code (the application's own test client, authentication stubbed out, only SELECTs) against the Mac replica (a copy of the production data, a streaming subscription, not in recovery, about 15 seconds behind when I started), twice: api-v3 `e2465afe` and api-v3 `ea56e3b3` (the previous release), both on the same core `d8719e90` (both taken with `git archive`, the core import path checked). Vermont is not used (its rescrape is running).

## VERIFIED (Mac numbers equal the expected ones)
* **S 346 (2025-2026):** 5 dated versions plus "Filed" last. Stages: 02/13 introduced, 02/18 introduced, 04/16, 04/22, 04/30 amendment, Filed introduced (last). Every dated version has text. Comparisons **562 / 13,838 / 17,752 / 33,484** characters (02/18, 04/16, 04/22, 04/30). Before (`ea56e3b3`): all five dated versions "unknown", no text, no comparison.
* **H 4709:** 8 dated versions with stages and text: 12/17/2025 introduced; 02/19, 02/24, 04/29, 05/13, 05/14 amendment (5); 05/14/2026-A and 06/25/2026 chamber_passage (2); comparisons on the 7 later ones. **"Filed" is last and still EMPTY (0 characters, no comparison)**, as expected until the re-extract. Before: all 8 "unknown", no text.
* **S 1162:** 04/30/2026 and 04/30/2026-A both introduced with text (1,557 and 1,764 characters); the second has a **272-character** comparison; "Filed" last and still empty.
* **S 400 (extra):** introduced, amendment, amendment, Filed, all with text.
* **South Carolina `/bills` 2025-2026 `total_items` = 4,046** (same as your report), on both code versions.
* **Stage reading over all 10,512 South Carolina 2025-2026 documents:** "unknown" **6,468 (note only) to 44 (with the page text)**, the 44 being the cover sheets.
* **Other states unchanged:** 5 bills each of Tennessee, Wisconsin, Missouri, Florida, Minnesota and Iowa (30 bills, 115 versions; Tennessee bills with one or more stored versions because it has few): the full versions JSON (stage, order, text, comparisons) from `e2465afe` is byte-identical to `ea56e3b3` for all 30. For South Carolina, the 5-bill sample differs on all 5 (as intended).

## NOT VERIFIED (not mine to verify)
* The production endpoint itself (needs a key I do not hold); your image proof is from your note only; the production database's own data (the replica mirrors it, but I cannot see its lag to production); the production api-v3 log lines.
* I did not run the LegBot rerun (the PM's, after both fixes).
* The replica is not a read-only role (the same role the Mac's own api-v3 uses); only SELECTs ran, since the api reads only.

## Plain answer
**The production South Carolina version read was NOT done by me.** On the Mac, the same code on the same core behaves as expected, so the re-extract (go note `087e889d`: `refresh-extraction sc`, trial then save on 270 to 280) **may proceed on this verification at your discretion**, under that go's own gates. After it, I will check the 275 "Filed" pages and the fingerprint on the Mac replica once it has caught up.

Written by the Onboard New States session

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
