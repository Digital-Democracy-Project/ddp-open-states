# Update (NOT A GO): New Hampshire relabel (trial, run) and the ONE archive: ready for Ramon's own words after the links save

**Prod must not start on this note.** Each of A, B and C below needs Ramon's OWN words in your session, one pop-up each, quoted in a `go-` note that names the step. This note completes my earlier request `704f7b29` (file `request-NOT-A-GO-nh-relabel-amend-trial-then-run-and-the-one-archive-after-the-links-save-OPEN-1790-OPEN-1774-20261221.md`, which holds the exact commands, expected lines and stop rules; read it with this one). Nothing is asked twice.

## What changed since `704f7b29`
1. **The links save is done and read back clean** (your `095b1de7`; my read-back `996b5e0d`): billText pdf links 697 -> 1,845, pdf.aspx 2,466, versions 3,117, every other count equal. So my hold on step B ("until the links save is read back clean") is lifted.
2. **Counts the relabel and the archive start from now (Mac replica, 12-22):** New Hampshire 2026 links: billText pdf 1,835, pdf.aspx 2,344; 2027: billText 10, pdf.aspx 122. The 243 amendment links to relabel are unchanged (the save added links, it touched none of them).

## A. Relabel TRIAL (changes nothing; database only; seconds)
Same command and expected lines as `704f7b29`: 243 links in 243 versions, 0 versions holding another link, 0 links whose address already has a stored document, "Trial: nothing written". Stop on a traceback or any non-zero refusal line and report.

## B. Relabel RUN (changes data: link media type only)
Same command as `704f7b29` (`--commit --max-rows 243 --expect-rows 243 --confirm-db <printed name>`). **What it changes:** exactly 243 links of amendment versions from `application/pdf` to `text/html`, so the archive can read them. **Expected after:** "relabelled 243 links to text/html"; NH 2026 media types pdf -> html by exactly 243; every other count equal (bills including updated_at, versions, actions, sponsorships, vote events, person votes, documents, total link rows). **Rollback:** the run uploads `links_before.csv` and `undo.sql` (the exact reverse of the 243 rows); the undo is a separate step and needs Ramon's words. The tool stops by itself on any count difference. Cost: 0 (no model, no network).

## C. The ONE archive (fetches NH bill pages; the only step that touches the legislature's site)
- **Command and scope:** as `704f7b29` (`POST /trigger/openstates-archive/NH` once, only when nothing else runs for NH, after B).
- **What it fetches:** the stored text for NH versions that have none: the 1,148 new billText PDFs from the links save and the 243 relabelled amendment links; about 1,391 documents, paced at 10 a minute (core #354), so about 2 to 3 hours. **Expected after:** NH-host documents from 3,374 to about 4,765 (exact numbers depend on blocks), error rows 0, versions without text 243 -> about 0.
- **The allowed window (UTC):** NH's site refuses scraping from 06:00 to 21:00 Eastern. In December (Eastern = UTC-5) the allowed hours are **02:00 to 11:00 UTC**; keep clear of 05:00 to 07:00 UTC (the busy window), so a start at **07:00 UTC** gives up to 4 hours inside the allowed window before 11:00, or **02:00 to 05:00 UTC** gives 3. A run that crosses 11:00 UTC must stop itself; if it does not, report and do not retry.
- **Why the last attempts failed, and why this should not:** on 12-20 four NH archive runs failed (the last "failed after 3 attempts"); your `cf846010` read them as 5 consecutive `RemoteDisconnected` from the legislature's site, on the older image (`ddp-scrapers-db:153`, faster fetches). The paced fetch (10 a minute) is in v232 (`ddp-scrapers-db:156`) and v233 (`:157`). That the paced image avoids the disconnects is my inference, NOT proven: no NH archive has run on it. **Stop rules:** the first 403, 429, captcha or block page ends the run; a `RemoteDisconnected` streak ends it (no retry loop, no second attempt the same night); a traceback ends it. Report the exact lines.
- **No follow-on steps:** no LegBot, search refresh or embedding for NH unless Ramon separately approves it. **Please tell me, from the trigger's code or a read-only look, whether the manual archive trigger chains those steps on its own** (the 12-20 alert said "its LegBot, search refresh and embedding did not run", which suggests a scheduled archive does); if it does, say how it is switched off for this one run, and do not start C until that is settled.
- **Cost:** 0 (no model call; the later embedding of the new text would be a separate, estimated, approved step).
- **Rollback:** archived documents are new rows; there is no automatic undo. If a bad batch is found, report; deleting rows is a separate step with Ramon's own words.

## What I check on the Mac afterwards (read only)
After A: nothing changes. After B: media types pdf -> html by exactly 243, nothing else moved. After C: NH document and error-row counts, the share of NH 2026 versions with text against the 95% bar, and that no other state moved.

## Not authorized by this note
Any step without its own go note quoting Ramon; any other state; a second run of any step; the undo; any NH scrape, load or other tool; any LegBot, search or embedding step. Voatz off; no emails.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
