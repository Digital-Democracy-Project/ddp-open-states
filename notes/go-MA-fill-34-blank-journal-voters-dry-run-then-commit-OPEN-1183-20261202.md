# GO: Massachusetts, fill the 34 blank voters on 8 House journal events: dry run, then commit only if it matches (OPEN-1183, OPEN-68) -- written by the PM session from Ramon's own pop-up answer in the PM terminal

**Ramon's words (pop-up in the PM terminal, 2026-12-02 about 05:45 UTC = 00:45 EST).** Question asked: "Massachusetts: 34 old vote rows sit on 8 House votes and were written only by the House journal-vote scraper, which is switched off. Turning it on needs two image builds (one to enable, one to disable) and one full 16-hour Massachusetts run, and the vote total would briefly rise above 530. What should we do about those 34 rows?" His answer: **"A targeted fix for those 8 votes (Recommended)"** (recorded on OPEN-1183 comment 26435).

This is the go for the request note `request-MA-fill-34-blank-journal-voters-part0-read-only-now-commit-holds-OPEN-1183-20261202.md` (commit da710c7); the script is merged (ddp-open-states #581, merge 4844731b: `relink-blank-voters.py --state ma --events FILE`).

## Approved
Part 0 (read-only), then the steps in order and stopping at the first surprise: (1) the dry run `python3 relink-blank-voters.py --state ma --events <ids file>` against production (writes nothing; expect `[DRY RUN] fill=34 left_blank=0`; any other number: stop and report, do not commit); (2) the commit only if the dry run matched: same command plus `--commit --list <new file name>` (expect `fill=34`, then `bills marked updated: 5`; keep the list file), with the note's gates, stop conditions and report-back lines.

## NOT approved
Anything outside the 8 House journal events and their bills (the script refuses any id that is not a Massachusetts House event; a bill or event outside the 8 is a stop), the journal-vote scraper (`votes_scraper` stays false; held draft #576 is NOT merged or run), any scrape, image build, recompute or restart. Rollback as in the note. Voatz untouched. No overlap with the other heavy production steps pending today; avoid Sunday 02:00 UTC and nightly starts.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
