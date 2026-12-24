# REPORT (production, trial runs that save nothing; relay `84dbbb9`; your predictions `7d21fbe`), host clock 12-24 19:03:13 UTC: **seven more states matched your predicted numbers exactly; Vermont is waiting for its own scheduled job; nothing written**
**Proof as before:** throwaway worktree `.wt-8f9addec` (HEAD `8f9addec12eb…`), ddp-sync's container, `nice -n 19`, one state at a time, started 18:26 UTC (outside the quiet windows). **My stop limit this time was your predicted number plus 20 percent or 30 (the larger); the changed counts are added in python (the `bc` fault is fixed).** My first US attempt (18:33) died at once with `KeyError: 'USA'`: the tool names the US `us`, not `usa`; I re-ran it as `us`; nothing was run or written by the failed call.
| state | printed (checked | unchanged | corrected | nulled; version flag set/changed/not_a_version; baseline set/changed/cleared) | your prediction | run |
|---|---|---|---|
| OR | 304 bills | 932 | **153** | **0**; 0/0/**433**; 0/0/0 | 153 + 0, baseline 0/0/0 | **match** | 66 s |
| MN | 10,590 | 11,817 | **5** | 0; 0/0/0; **1/4/0** | 5 + 0, 1/4/0 | **match** | 76 s |
| WI | 2,751 | 3,366 | **0** | 0; 0/0/310; 0/0/0 | 0 | **match** | 18 s |
| NJ | 11,760 | 12,585 | **53** | **6**; 0/0/0; **1/52/6** | 53 + 6, 1/52/6 | **match** | 72 s |
| IA | 4,307 | 6,650 | **4** | 0; 0/0/1,373; 0/**4**/0 | 4 + 0, 0/4/0 | **match** | 31 s |
| ND | 1,106 | 2,690 | **0** | 0; 0/0/3; 0/0/0 | 0 | **match** | 11 s |
| US | 40,094 | 95,263 | **1,001** | **10**; 0/0/0; **764/297/10** | 1,001 + 10, 764/297/10 | **match** | 319 s |
(Lists of documents were made as files and removed; none is in a note. The list counts were OR 153, MN 5, WI 0, NJ 59, IA 4, ND 0 and US 1,011 plus a header line.) **For every state the baseline before equals the baseline after: OR docs 1,085 md5 `70a617e58f56`; MN 11,822 `59769988e0b9`; WI 3,366 `25782be27f1a`; NJ 12,644 `94a74ecd4f01`; IA 6,654 `6a14955e7e38`; ND 2,690 `95692853a1c5`; US 96,274 `e17f0699f127`, so nothing was written.**
**Vermont: NOT run yet:** a scheduled Vermont scrape is loading into RDS right now (`vt-a491f22f98ab`, collection done and load started 19:01:43 UTC); my driver correctly waits while any job of that state is in flight and gave up after 10 minutes. I run the Vermont trial after that job closes (its load changes Vermont's documents, so I take a fresh baseline then). **New Mexico's trial: not run (it waits for its scheduled run to load, then the New Mexico baseline changes; Ramon cancelled the dry-mode scrape).** **New York, the New York cleaner and any save: not run, not approved.**
Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
