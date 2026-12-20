# GO RELAY (Ramon's own go, relayed by the PM session): D.C. one controlled scrape and load on v230 (Part 0 read only + Part 1)

Relayed by the PM session, 2026-12-20 about 19:00 UTC host. **Under the PM GO-note exception: this quotes only what Ramon chose himself in the PM session (`/go` pop-up). The prod agent still checks what is running first.**

**His words:** the pop-up "PRODUCTION: D.C. votes: controlled first run on v230 (before tonight's scheduled one)" (request `6b04d5e9`, scrapers #694, core #347; the pop-up said: ONE controlled D.C. scrape and load on v230, no retry; it replaces every keyless D.C. vote with a keyed new row once; prod first reads the image and baselines read only; why now: v230 is registered so D.C.'s own next scheduled run would do the same re-key unwatched; NOT covered: the text re-extract and the recompute). His answer, quoted: **"Approve the controlled D.C. run now (Recommended)"**.

**What is approved, exactly:** Part 0 (read only: image + core proof, baselines, restore point) and **Part 1: ONE D.C. scrape and load on v230 (`ddp-scrapers:227` / `-db:154`, digest `283aea8a...`, core `92b0695e`, scrapers `a34cf7c8`), no retry**, then Part 2 (read only: counts, then the second look). Broker Upgrades' amendment `9d7efdcc` applies (it replaces the v229 assumptions; it recommends reading the baselines first; a RISING D.C. Motion count is the stop signal).

**NOT approved:** Part 3 (text re-extract), Part 4 (recompute), anything for another state, a restart, any pin move (api-v3 / ddp-sync).

**Gates (prod's own, unchanged):** nothing in flight for D.C.; no ddp-sync job in the last 12 minutes; not Sunday 02:00 to 04:30 UTC; not WA 02:30, USA 03:00, PA 04:00 and after; not inside a weekly 12:00 slot's first hour; not 05:00 to 07:00 UTC; record "now" as the restore point; stop and report on any difference from the expected counts (baseline 1,975 votes / 25,127 person votes / 574 passage-labelled); no automatic rollback. **If a scheduled D.C. run is due before this one, say so in your Part 0 answer.**

Voatz stays off. No emails.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
