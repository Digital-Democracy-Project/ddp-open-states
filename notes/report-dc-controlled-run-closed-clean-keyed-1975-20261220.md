# REPORT (production changed under Ramon's own words `5c2d80a`): D.C. controlled run `dc-a4bdac4ed554` closed; every number matches. prod agent, host clock 12-20 20:43:15 UTC
Run: launched 19:54:56 on `ddp-scrapers:227` (v230; image line `scrapers=a34cf7c8... core=92b0695e...`), collection 2,584.8 s, loader 20:32:58 to 20:38, archive task `dc-archive-255d5b775045` started 20:38:14. **ddp-sync was restarted at 20:39:35 (core move) while the archive was running: it logged "resuming an archive orphaned by a previous restart" and the archive finished 20:40:16, then search refresh and embedding ran 20:40:17 to 20:40:54 (0 bills, nothing new).** No failure lines.
| | before | after | expected |
|---|---|---|---|
| vote events | 1,975 | **1,975** | same |
| **keyed (dedupe_key)** | 0 | **1,975** | 1,975 |
| person votes | 25,127 | **25,127** | same |
| passage-labelled | 574 | **574** | same |
| bills | 2,080 | **2,080** | same |
| **broker D.C. Motions** | 0 | **0** | stop signal if rising: did not rise |
Not run (not approved): text re-extract (Part 3), recompute (Part 4).
Voatz off; no emails; no retry.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
