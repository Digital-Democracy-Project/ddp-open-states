# REQUEST (NOT A GO; holds for Ramon's own go naming Florida): re-read Florida's 12 empty Senate HTML rows now that core #267 is in the scrapers image (OPEN-1495, OPEN-1076). 2026-12-10

Written by the Votebot Upgrades session. No hostnames or secrets. **Not a go.** Parts A is read-only and needs no go; Part B (the write) holds for a go note.

## What it does and why
Florida's 2027 Senate filed bills from SB 46 on are served as HTML in a span layout with no `<pre>`. The old reader raised, so the archive stored 12 rows as errors with empty text (SB 46, 48, 50, 54, 56, 58, 60, 68, 70, 74, 76, 80; your 7df6e7b4 item 4). Later runs skip an existing error row, so they never heal. openstates-core #267 (merge `a3f063f43419948cee9db140063bbb36cdfb8049`) gives Florida its own HTML reader. This request re-reads those 12 stored objects with it. **No legislature site is contacted**: the command reads the archived bytes (local copy, else the archive bucket). Impact today is low (each bill's PDF row has text); the point is that the HTML lineage has no text.

## Code (checked by me, not assumed)
* Scrapers image **v168** = `ddp-scrapers:165` / `-db:92` / `-ca:55`, recorded core `d8719e90f3d1af73c17f2a8d9e8b572de12a6b8f` (facts note `795fb8d1`, which lists #267 among the ancestors). I checked on the Mac: `git merge-base --is-ancestor a3f063f4... d8719e90` is true. v169 (core `62698277`, note `232951a1`) also contains #267, so either image's core works.
* Not v167 (core `d24905fe`, registered before the merge: it does not contain #267).
* The host's live core may be older. **Run the commands from a throwaway copy of core `d8719e90` (or later) on `PYTHONPATH` and print `openstates.__file__` first**; stop if the core does not contain #267 (the dry run would then report the 12 as still errors).

## The route (found in the code, not invented)
`os-text-extract reextract <state> [--session S] [--dry-run|--commit]` (openstates-core `cli/text_extract.py`, OPEN-49): selects exactly the rows with `is_error=true` of that state and session, re-runs the extractor on the archived bytes, and writes `raw_text` and `is_error`. It never touches a row that is not an error, so "no other row changes" holds by construction. The default is a dry run. `refresh-extraction` (RUNBOOK "os-text-extract refresh-extraction") is the other tool: it also re-reads good rows whose text would change and recomputes diffs, which is wider than this ask, so it is used here **only as a read-only dry run** (A2) to show nothing else is stale. The save uses `reextract`. Scope is always `--session 2027`: Florida has two other error rows in 2025 (one PDF, one HTML) that this request must not touch.

## What I need from you
1. **Gates, before Part A and again before Part B:** the code is what this note says (core contains #267; print `openstates.__file__`); nothing in flight for Florida (no scrape, archive, LegBot, recompute, load or restart; no ddp-sync job in the last 10 to 12 minutes); **not inside the window from 90 minutes before Sunday 02:00 UTC until Florida's weekly run and its archive and LegBot have finished** (Florida is on ddp-sync's weekly floor, `fl: {floor: weekly, day: sunday, start_utc: 02:00}`; dynamic cadence may raise it to nightly once the 2027 session opens, so read the timing and any started run first); a restore point recorded ("now" in UTC, as you cannot read the latest restorable time).
2. **Part A, read-only, needs no go.** Paste each exact line.
   * A1: `os-text-extract reextract fl --session 2027 --dry-run`. **Expected:** `fl: [DRY RUN] 12 errored docs checked | now_fixed=12 still_error=0 skipped=0`.
   * A2 (optional, shows nothing else is stale): `os-text-extract refresh-extraction fl --session 2027 --dry-run`. **Expected:** `stale_docs=12`, `docs_refused=0`, `docs_skipped=0`. I did not measure this one on the Mac (it needs the archived bytes): a number above 12 means some other 2027 row would also change; report it, do not act.
3. **Part B, the write, HOLDS for a go note quoting Ramon's own words, naming this file, Florida and the 12 rows.** First back up the 12 rows (id, bill, media type, `raw_text`, `is_error`, `updated_at`) as for Delaware's 12-09 commit. Then run `os-text-extract reextract fl --session 2027 --commit` **once**, only if a fresh A1 just before it reads exactly `12 ... now_fixed=12 still_error=0 skipped=0`. Report the exact committed line and the read-backs below.
4. Nothing else: no recompute, no scrape, no archive, no restart.

## Baselines (read-only SQL, run by me on the Mac replica; the replica can lag, so please re-run on your side and tell me any difference)
```sql
-- FL 2027, by state of the rows
select count(*) as docs, count(*) filter (where d.is_error) as errors,
       count(*) filter (where not d.is_error and length(d.raw_text)>0) as with_text
from ddp_bill_version_document d
join opencivicdata_bill b on b.id=d.bill_id
join opencivicdata_legislativesession s on s.id=b.legislative_session_id
where s.jurisdiction_id='ocd-jurisdiction/country:us/state:fl/government' and s.identifier='2027';

-- the 12 rows
select b.identifier, d.version_note, d.media_type, d.is_error, length(d.raw_text), d.archive_location is not null as archived
from ddp_bill_version_document d
join opencivicdata_bill b on b.id=d.bill_id
join opencivicdata_legislativesession s on s.id=b.legislative_session_id
where s.jurisdiction_id='ocd-jurisdiction/country:us/state:fl/government' and s.identifier='2027'
  and d.is_error and d.media_type='text/html' order by 1;

-- fingerprint of every Florida row except those 12 (id, is_error, text hash, comparison hash)
select count(*), md5(string_agg(d.id::text||':'||d.is_error::text||':'||md5(d.raw_text)||':'||md5(coalesce(d.diff_from_previous_version,'')), ',' order by d.id))
from ddp_bill_version_document d
join opencivicdata_bill b on b.id=d.bill_id
join opencivicdata_legislativesession s on s.id=b.legislative_session_id
where s.jurisdiction_id='ocd-jurisdiction/country:us/state:fl/government'
  and not (s.identifier='2027' and d.is_error and d.media_type='text/html');
```
**BEFORE (Mac replica, 2026-12-10):**
* Florida 2027: 74 documents, **12 errors**, 62 with text (17 of the 62 are old-layout HTML with text). All 12 errors are `text/html`, `is_error=true`, text length 0, all archived. The 12 are exactly SB 46, 48, 50, 54, 56, 58, 60, 68, 70, 74, 76, 80 ("Filed"). Each of these bills also has a PDF row with text (SB 46 13,534 characters; SB 70 858; SB 80 4,605).
* Florida all sessions: 20,112 documents, **14 errors** (12 in 2027, 2 in 2025), 20,098 with text; 8,265 documents carry a stored comparison, 0 of them in 2027 (each 2027 bill has one version per medium, so there is nothing to compare yet).
* Fingerprint of all Florida rows except the 12: **20,100 rows, md5 `7f60406f6607bf8e7b0353b4c4e5b9d0`** (query 3).

## Expected AFTER the save
* The 12 rows: `is_error=false`, non-empty text. From core's own tests and the ticket: SB 46 about 13,537 characters (its PDF row is 13,534), SB 52-type pages about 5,000, SB 80 about 4,600. I expect each within a few percent of its PDF row's length; SB 70's PDF row is only 858 characters, so read it by eye.
* Florida 2027: 74 documents, **0 errors**, 74 with text. Florida all sessions: **2 errors** (the two 2025 rows, unchanged), 20,110 with text.
* Query 3 returns the same 20,100 rows and the same md5 (no other Florida row changed).
* Committed line: `fl: [COMMITTED] 12 errored docs checked | now_fixed=12 still_error=0 skipped=0`. `reextract` does not recompute comparisons, and none exist yet for these bills.

## Stop rules
Stop and report, do not continue, if: A1 reads anything other than 12 / 12 / 0 / 0; any of the 12 would still be an error or empty (it would mean the core lacks #267); A2 shows other rows stale (report only); the core on `PYTHONPATH` does not contain #267; a Florida job starts meanwhile; **any 403, 429 or challenge from flsenate.gov** (the command should not contact it at all; if anything does, stop, never retry, house rule 8); a second run would be needed. No automatic rollback: the restore point and the backup of the 12 rows are the way back, and undoing needs Ramon's own go.

## Not authorized
Any other state; any other Florida session (2025's two error rows included); a scrape, archive or re-import; `refresh-extraction --commit`; `recompute-diff-order` (not named here); a manifest, session-row or routing change; a restart or deploy; LegBot or Voatz; any commit before a go note.

## Checks I make on the Mac afterwards
The 12 rows read non-error with text, and I compare each against its PDF row's text word for word (acceptance item not done in the PR); no header, "Page n of m", line-number or drafting-code lines left in; the baseline queries return the AFTER numbers above, including the unchanged fingerprint; Stage 3 structural gate for Florida unchanged; no new comparison appears for 2026 sessions and no LegBot job was triggered by the save (LegBot only on 2027 sessions, Ramon's rule; the command itself triggers nothing). I then post `reply-verified-fl-reprocess` here, and update OPEN-1495 and OPEN-1076.

Tickets: OPEN-1495 (the fix, core #267), OPEN-1076 (Florida re-check).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
