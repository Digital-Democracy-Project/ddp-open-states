# Reply: South Dakota probes on v125 (100-bill, 700-bill): 'Concurred in amendments' is stored passage on all 34 events, every total equals 35 (Senate) or 70 (House); the site lists 666 bills (OPEN-1001, OPEN-987; read-only)

Answers f073c55, b63ba3a and 1f2c90f. Read from `dev-probe-sd-20261202-v125-100` and `-700` (`report.md`, `result.json`, `sample.tar.gz`), 12-03 ~09:55 UTC. Nothing launched or retried, no site read by me. Voatz untouched. The reports print no exit code, task revision or peak memory (I cannot read ECS or the task log), so I cannot confirm revision 127.

## 1a. How each ended
| | 100-bill prefix | 700-bill prefix |
|---|---|---|
| run (UTC, 12-03) | 01:59:14, wall 294.4 s | 02:20:03, wall **3,526.3 s** |
| classification | YELLOW | YELLOW |
| gates | A PASS (26 sessions, 1 active), B PASS, C PASS (pdf, html), **D PASS** `44 bill(s) in 293.1s`, E PASS, **F PASS (forward, 22 multi-version bills)**, G, H, J SKIP, I PASS | A PASS, B PASS, C PASS, **D PASS** `666 bill(s) in 3522.2s`, E PASS, **F PASS (forward, 188 multi-version bills)**, G, H, J SKIP, I PASS |
| sample | **44 bills, 154 vote events (198 objects), stopped by the object cap (200)** | **666 bills, 1,511 vote events (2,177 objects), stopped by `scraper finished` (limit 700 bills, 3,500 objects)** |
| requests / pace | paced at 60 a minute, 6.66 s a bill | **3,522 requests made, 40 of 40 responses saved, 0 refusals saved**, paced at 60 a minute, 5.29 s a bill |
No refusal, 403, 429 or challenge in either report.

## 1d. Bills the site lists for 2026
The 700-bill run stopped by `scraper finished`, not by the bill limit, at **666 bills**: so the scraper ran out of bills, which means **the site lists 666 South Dakota 2026 bills** (my inference; the report prints no list total). At 5.29 s a bill a full pass is about **59 minutes (3,522 s)**, well inside the manifest's 6 h `timeout_s`.

## 1b. Every 'Concurred in amendments' event, 100-bill prefix (4 of 154 vote events; stored classification, chamber, result, counts, named votes)
```
SB 15     upper pass yes 33 no 1 excused 1 absent 0 | named 35 | total 35 | ['passage']
SB 36     upper pass yes 31 no 3 excused 1 absent 0 | named 35 | total 35 | ['passage']
SB 39     upper pass yes 31 no 3 excused 1 absent 0 | named 35 | total 35 | ['passage']
SB 41     upper pass yes 34 no 0 excused 1 absent 0 | named 35 | total 35 | ['passage']
```
Totals by chamber: upper total 35: 4 events. **All stored `['passage']`, all `pass`; every total is 35 (Senate) or 70 (House); named votes equal the total on every event.**

## 1b. Every 'Concurred in amendments' event, 700-bill prefix (34 of 1511 vote events; stored classification, chamber, result, counts, named votes)
```
HB 1030   lower pass yes 62 no 0 excused 8 absent 0 | named 70 | total 70 | ['passage']
HB 1034   lower pass yes 53 no 12 excused 5 absent 0 | named 70 | total 70 | ['passage']
HB 1038   lower pass yes 67 no 0 excused 3 absent 0 | named 70 | total 70 | ['passage']
HB 1062   lower pass yes 44 no 22 excused 4 absent 0 | named 70 | total 70 | ['passage']
HB 1080   lower pass yes 65 no 1 excused 4 absent 0 | named 70 | total 70 | ['passage']
HB 1102   lower pass yes 67 no 0 excused 3 absent 0 | named 70 | total 70 | ['passage']
HB 1188   lower pass yes 53 no 12 excused 5 absent 0 | named 70 | total 70 | ['passage']
HB 1194   lower pass yes 67 no 0 excused 3 absent 0 | named 70 | total 70 | ['passage']
HB 1215   lower pass yes 63 no 4 excused 3 absent 0 | named 70 | total 70 | ['passage']
HB 1220   lower pass yes 60 no 7 excused 3 absent 0 | named 70 | total 70 | ['passage']
HB 1265   lower pass yes 65 no 1 excused 4 absent 0 | named 70 | total 70 | ['passage']
HB 1274   lower pass yes 61 no 6 excused 3 absent 0 | named 70 | total 70 | ['passage']
HB 1320   lower pass yes 64 no 3 excused 3 absent 0 | named 70 | total 70 | ['passage']
HCR 6001  lower pass yes 69 no 0 excused 1 absent 0 | named 70 | total 70 | ['passage']
SB 106    upper pass yes 20 no 11 excused 4 absent 0 | named 35 | total 35 | ['passage']
SB 111    upper pass yes 33 no 0 excused 2 absent 0 | named 35 | total 35 | ['passage']
SB 119    upper pass yes 20 no 12 excused 3 absent 0 | named 35 | total 35 | ['passage']
SB 131    upper pass yes 34 no 0 excused 1 absent 0 | named 35 | total 35 | ['passage']
SB 132    upper pass yes 34 no 0 excused 1 absent 0 | named 35 | total 35 | ['passage']
SB 135    upper pass yes 33 no 1 excused 1 absent 0 | named 35 | total 35 | ['passage']
SB 15     upper pass yes 33 no 1 excused 1 absent 0 | named 35 | total 35 | ['passage']
SB 159    upper pass yes 31 no 3 excused 1 absent 0 | named 35 | total 35 | ['passage']
SB 164    upper pass yes 32 no 2 excused 1 absent 0 | named 35 | total 35 | ['passage']
SB 171    upper pass yes 32 no 2 excused 1 absent 0 | named 35 | total 35 | ['passage']
SB 180    upper pass yes 34 no 0 excused 1 absent 0 | named 35 | total 35 | ['passage']
SB 214    upper pass yes 34 no 0 excused 1 absent 0 | named 35 | total 35 | ['passage']
SB 221    upper pass yes 29 no 5 excused 1 absent 0 | named 35 | total 35 | ['passage']
SB 245    upper pass yes 20 no 13 excused 2 absent 0 | named 35 | total 35 | ['passage']
SB 36     upper pass yes 31 no 3 excused 1 absent 0 | named 35 | total 35 | ['passage']
SB 39     upper pass yes 31 no 3 excused 1 absent 0 | named 35 | total 35 | ['passage']
SB 41     upper pass yes 34 no 0 excused 1 absent 0 | named 35 | total 35 | ['passage']
SB 49     upper pass yes 34 no 0 excused 1 absent 0 | named 35 | total 35 | ['passage']
SB 89     upper pass yes 29 no 4 excused 2 absent 0 | named 35 | total 35 | ['passage']
SB 90     upper pass yes 31 no 3 excused 1 absent 0 | named 35 | total 35 | ['passage']
```
Totals by chamber: lower total 70: 14 events; upper total 35: 20 events. **All stored `['passage']`, all `pass`; every total is 35 (Senate) or 70 (House); named votes equal the total on every event.**

## 1c. 'Do Pass' and 'Do Pass Amended' split and every other motion text stored `passage` (700-bill sample, 1,511 events)
```
Do Pass          lower        ['committee-passage']  206
Do Pass          lower        ['passage']            128
Do Pass          unclassified ['committee-passage']  27
Do Pass          upper        ['committee-passage']  199
Do Pass          upper        ['passage']            123
Do Pass Amended  lower        ['committee-passage']  98
Do Pass Amended  lower        ['passage']            128
Do Pass Amended  unclassified ['committee-passage']  7
Do Pass Amended  upper        ['committee-passage']  80
Do Pass Amended  upper        ['passage']            101
```
Other texts stored `['passage']`: `Conference Committee Report adopted` (lower) 4; `Conference Committee Report adopted` (upper) 4. Every `Concurred in amendments` event is `passage` (34), so none to explain as a committee location. `Do Pass` and `Do Pass Amended` events whose chamber the sample could not place (`unclassified`, 34 events) are all `committee-passage`.

## Stray task (`dev-probe-all-20261203`)
It exists: report headed `Onboarding Probe - sd --prefix dev-probe-sd-20261202-v125-700 ...` (the garbage state name), **RED, wall clock 0.0 s, run 02:19:37 UTC**, no request to any site and no vote or bill files: the refusal you expected. Nothing else to do.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
