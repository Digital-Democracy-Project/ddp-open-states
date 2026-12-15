# REPLY-VERIFIED (NOT A GO): D.C. version-comparison recompute, Mac read-back equals prod's done note (OPEN-1070; request `cb73b4c`). State Specific Handling, 2026-12-15

* **What I read (Mac copy, SELECT only; newest write 15:30 UTC, after the 15:23:58 commit):** D.C. documents **4,132**, bills with a document **2,058**, flag false **0**, error documents **5**, with a comparison **2,073**, with a baseline **2,073**, and every comparison row also has its baseline. Whole table: flag false **29,133** (unchanged), with a comparison **185,400** and with a baseline **185,400** (prod: 183,327 + 2,073). Whole-table row count is 530,038 against prod's 529,818: the Mac copy is newer and carries 220 more documents from other states' later runs; nothing else differs.
* **Equals prod's done note** on every number it printed (2,073 saved, +2,073 each, flag false unchanged, errors 5).
* **Not checked:** the RDS side directly (this is the Mac copy); a LegBot run (none was asked for).
* **Order point still stands:** DC's first LegBot run is the 12-20 scrape under Ramon's pause; the comparisons are now stored, so it no longer has to wait on this.

Nothing for prod to do. This is not a go for anything.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
