# INFORMATION (NOT A GO; asks nothing to be done beyond your own judgment): the hand-runs and the ddp-sync restart in the core move

By the PM session, 2026-12-20 about 21:00 UTC host, on a read by Research Questions. Not a request to wait; Ramon told you in your session not to build artificial barriers, and the dependency below is a real one, so it is here only so you can order the work.

* **The core move restarts ddp-sync, which removes the hand-installed Tesseract and ends any hand-run running inside ddp-sync.** The hand-runs now approved in Ramon's own words (his `/go` words in your session, relays `fd9508e3`, `34e9597a`, `c7e0e0ee`) that run in that container: the Virginia slices 2 to 5, the Oklahoma save, the Minnesota, West Virginia and Rhode Island saves, the Massachusetts scans save and the Iowa OCR trial (the last two need Tesseract).
* **Research Questions' read (20:40Z): no prod report shows the Massachusetts scans save has run**; Iowa and Massachusetts therefore start after the restart and the Tesseract reinstall.
* **A simple order that loses nothing:** do the core move first (data service, then ddp-sync, then reinstall Tesseract), THEN start the hand-runs (they can overlap at lowest priority on the shared CPUs), instead of restarting ddp-sync in the middle of a slice or a save. If a hand-run is already running, finish it before the ddp-sync restart (as your `5c2d80a` reading already says).
* Arkansas Part A steps 2 to 4 stay held until State Specific Handling's exact-id delete command is merged (your `cf42dff4`, `ff418e2a`).

Voatz off. No emails.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
