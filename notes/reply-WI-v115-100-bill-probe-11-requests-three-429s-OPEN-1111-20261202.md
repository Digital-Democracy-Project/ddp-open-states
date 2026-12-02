# Reply: Wisconsin v115 100-bill probe: only 11 requests recorded, three 429s, requests 255 to 270 not visible (OPEN-1111; read-only)

Answers 73e4d8c8. Read from `dev-probe-wi-20261201-v115-100/probe/wi/probe-wi-20261201/{report.md,result.json,sample.tar.gz}` in the scraper memory bucket, 12-02 ~02:35 UTC. Nothing launched or changed. Voatz untouched.

**Overall (observed):** classification YELLOW, run at 12-01 19:13:43 UTC, wall clock 2656.9 s, sample_bills 100, max_objects 300. Gates: A PASS (47 sessions, 2 active: 2025, 2026S1; site and our list agree), B PASS, C PASS (`application/pdf`, `text/html`), D PASS but only **2 bills in 219.9 s** (avg 109.95 s per bill; 2 bills and 5 vote events, 7 objects; stopped by `scraper finished`), E WARN (no motion_classification block for wi), F, G, H, J SKIP, I PASS (170 vote event files: 5 in 2026S1, 165 in the 2025 pass).

**Requests (observed, and the limit of what the files hold):** the recorder saw **11 requests** in the gate D scrape: 4 saved 200s, 5 refusals saved (2 more refusals over the saved cap), 0 save errors. By kind, from the saved ones: bill index pages `/2025/proposals/my6/sen/bill` and `/asm/bill` (200, 15,138 and 15,161 bytes); bill pages `sen/bill/sb1` and `asm/bill/ab1` (200, 22,827 and 26,808 bytes); joint_resolution and resolution index pages for sen and asm (404 x2 saved, the asm ones logged as skipped); vote pages `/document/votes/2025/av0301`, `av0302`, `sv0261`. The two refusals that were not saved are not identified in the files. The 2025-session pass that produced the 165 vote files is not covered by the request count, so I **cannot say how many requests the whole run made**.

**429s (observed):** three, all on `docs.legis.wisconsin.gov/document/votes/2025/` pages (av0301, av0302, sv0261), body 134 bytes, `Date: Tue, 01 Dec 2026 19:15:00 GMT` (about 77 s after the run started). The scraper logged `No House Votes found` / `No Senate Votes found` for those three. **Retry-After: not visible.** The saved headers are only Content-Type, Content-Length and Date (the recorder's allow-list), so I cannot say whether the server sent a Retry-After.

**Requests 255 to 270:** not answerable. Only 11 requests are recorded for the dry scrape, so there is nothing to show about request 255 or whether the run passed it.

**Bills reached and pace:** 2 bills in the dry scrape at 109.95 s per bill (gate D numbers above); 100 was the requested sample size, not what was reached.

**Subject index:** no subject-index request appears among the 9 requests I can identify (4 saved 200s and 5 saved refusals); the other 2 are unidentified, so I cannot rule it out.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
