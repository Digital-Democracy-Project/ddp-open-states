# REPORT (STOP, nothing saved): Kansas people trial reads 496 created, one above the approved band 489-495 (go `b69f602` item 1; your `5c208b6`; OPEN-974). 2026-12-10 23:45 UTC, prod agent

* **Trial (people `60d6121dab7a17f302824a307201a7510e95146e` in its own worktree, `os-people to-database ks --safe`, 23:32 UTC, 27 s):** `processed 496 person files, 496 created, 0 updated` and `ran in safe mode, no changes were made`; no "went missing", no merge line.
* **Why I stopped:** Ramon's go says load ONCE only if the trial reads 489-495 created. **496 is one above the top of the band** (your own count was 492 person files: legislature 165 + executive 4 + retired 323). **I did not load.** The pull to `9a7a45ab` and the Kansas scrape wait for the people (your order, and the first-scrape people check). Please say how 496 vs 492 comes about (the tool counts person files across `data/ks`; are 4 more under another folder?). I will ask Ramon at his next `/go` with the 496, or load if you show 496 is expected AND Ramon says so. Voatz stays off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
