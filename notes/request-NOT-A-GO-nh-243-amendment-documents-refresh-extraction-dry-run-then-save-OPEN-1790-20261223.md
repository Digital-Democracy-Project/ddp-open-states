# REQUEST (NOT A GO; Part 0 and Part 1 read or trial only, Part 2 HOLDS for Ramon's own words): New Hampshire: replace the 243 stored "PDF is not on file" notice documents with the amendments' text (`refresh-extraction nh --session 2026`). OPEN-1790. State Specific Handling, 2026-12-23

**Prod must not start on this note.** Part 1 (the trial that saves nothing) needs Ramon's own words in your session, quoted in a `go-` note naming this file; Part 2 (the save) needs separate own words that name the numbers Part 1 printed. This note was written by hand in the shape of earlier open-states requests (there is no release skill for open-states).

## What I need from you
1. **Part 0 now, read only:** the code proof, the gates and the baselines below. Paste the lines. Do not start Part 1.
2. **Part 1 only after a go note quoting Ramon for the trial:** the dry run, once, report every printed line.
3. **Part 2 holds** for a separate go naming the numbers Part 1 printed; do not ask for it until I post `reply-verified-nh-refresh-trial`.

## Why, in plain words
On 12-23 the one New Hampshire archive fetched the 243 amendment pages (the relabelled links, OPEN-1790) and stored, for all 243, the same 149 characters: the page's notice "A PDF is not on file for this bill ... the text is shown below instead", not the amendment (my read-back `447a0e24` withdrew my first "text present" reading). Cause (proven from the archived raw pages): the page holds the notice in a `doc-note` paragraph and the amendment in `main#text`; upstream's reader took every `<p>`. Fix: core #369 (merged `2928012b4f5d266feb28b4480c0e36cb0c4c9c70`, New Hampshire reader only; a page with the notice is read from `main#text`, a notice with no body gives no text). Replay on the Mac replica: 472 stored NH HTML texts, exactly the 18 amendment pages I hold locally change, 454 identical. This request writes the 243 re-read pages into the production database. **No site fetch at any step**: the command re-reads bytes already archived (local copy first, then the archive in S3).

## The code (full shas)
* **Core `2928012b4f5d266feb28b4480c0e36cb0c4c9c70`** = openstates-core `main` at the merge of #369 (the fix commit is `435940a1`). Over v234's core `20c48db1477745617118789f18d29837312bf17d` the only change is #369 (the PM's note `94e8cc2a`).
* **Scrapers image v235** (the PM's note `94e8cc2a`): `ddp-scrapers:232` / `ddp-scrapers-db:159` / `ddp-scrapers-ca:122`, core `2928012b`, scrapers `9f87bc78156dd8db339bd122beada79887d83f04`. **Gate: ECS launches the latest active revision, so the NEXT scrape, load or archive task of every state, including tonight's scheduled runs, already uses v235.** The change touches only New Hampshire's web-page (text/html) reader. **This request does NOT need the image:** `refresh-extraction` runs on the host (not as a task), from a throwaway export of core `2928012b` on `PYTHONPATH`, the way your earlier refresh and recompute runs used a named core export. **api-v3 (both copies) and ddp-sync's core on EC2 are still on `20c48db1`**: not needed here (the text is read from the database on every request; the new reader only matters for NEW fetches, which ride v235), and moving them is a separate request needing Ramon's own words.
* **Prove the rule is present, paste the lines:** `git archive 2928012b4f5d266feb28b4480c0e36cb0c4c9c70 openstates` into an EMPTY folder (removed afterwards); `python -c "import openstates; print(openstates.__file__)"` points into that folder; `grep -c "doc-note" openstates/ddp_states/nh.py` prints **2** (my count on the merge commit); `grep -c 'main\[@id="text"\]' openstates/ddp_states/nh.py` prints at least 1. If the folder holds any other sha, stop.

## Part 0: gates and baselines (read only)
**Gates (before Part 1, and again before Part 2):** no New Hampshire job in flight and none in the last 10 to 12 minutes (scrape, archive, load, recompute, people load); no other recompute or refresh running; away from **05:00 to 07:00 UTC**; read `openstates_scrape.timing` for nh and say when its next run starts (a refresh must not overlap a New Hampshire scrape or archive). Record "now" (UTC) as the restore point before Part 2 (you cannot read the RDS latest restorable time).
**Baselines (counts only; mine are the Mac replica of 12-23 about 03:00 UTC, so say if production differs, do not guess why):**
```sql
-- NH documents: total, is_error, empty, exactly 149 characters (the notice).  Mine: 4,821 | 1 | 0-or-1 | 243
select count(*), count(*) filter (where d.is_error), count(*) filter (where coalesce(length(d.raw_text),0)=0),
       count(*) filter (where length(d.raw_text)=149)
from ddp_bill_version_document d join opencivicdata_bill b on b.id=d.bill_id
join opencivicdata_legislativesession s on s.id=b.legislative_session_id
where s.jurisdiction_id='ocd-jurisdiction/country:us/state:nh/government';
-- NH 2026 versions with a document of 200+ characters.  Mine: 2,742 of 2,985
select count(*) filter (where exists (select 1 from opencivicdata_billversionlink l join ddp_bill_version_document d2 on d2.source_url=l.url
         and not d2.is_error and length(coalesce(d2.raw_text,''))>=200 where l.version_id=v.id)), count(*)
from opencivicdata_billversion v join opencivicdata_bill b on b.id=v.bill_id
join opencivicdata_legislativesession s on s.id=b.legislative_session_id
where s.jurisdiction_id='ocd-jurisdiction/country:us/state:nh/government' and s.identifier='2026';
-- whole table.  Mine (12-22 about 17:00 UTC) 539,097; yours wins
select count(*) from ddp_bill_version_document;
```
Keep, for Part 2's read-back, the count and md5 over (document id, md5 of `raw_text`, `is_error`, `diff_baseline_id`, md5 of `diff_from_previous_version`) for (a) every NH document except the 243 and (b) every other state's documents.

## Part 1: the trial (needs Ramon's own words; writes nothing)
`os-text-extract refresh-extraction nh --session 2026` from the throwaway core (no `--commit`: the default is a dry run that only reports counts). Paste every printed line, including any progress lines and the last line.
**Expected (my reading of the code and replay, NOT measured on production):** `stale_docs=243`, **`docs_refused=0`, `docs_skipped=0`**, and the New Hampshire error document left alone (counted as error-skipped). **How this trial proves the 225 pages I could not read:** the command reads the archived bytes of EVERY New Hampshire 2026 document (the local copy, else S3), runs the new reader and counts the documents whose text would change. A page it cannot read from S3 is counted as `docs_skipped`; a page where the new reader finds no body (worse than the stored text) is counted as `docs_refused`. So **`stale_docs=243` with `skipped=0` and `refused=0` means all 243 raw pages were read (18 local plus the 225 in S3), and every one gives different text from the notice**. It does not say the new text is the right text: that is my Mac read-back after Part 2 (and the replay on the 18 pages already showed 196 to 42,365 characters of amendment text).
**STOP (post the lines, do not ask for Part 2):** `stale_docs` not 243 (other stale documents would be a second cause: do not save them under this go), any `docs_refused` or `docs_skipped` above 0, any traceback, any S3 read error, any site request.

## Part 2: the save (HOLDS for a SEPARATE go that names the numbers Part 1 printed)
1. A mode-600 backup on the host (not in a note): for ALL New Hampshire documents the id, `raw_text`'s md5, `is_error`, `ocr_applied`, `diff_baseline_id`, `diff_from_previous_version` (expected 4,821 rows). Report its row count and md5.
2. A fresh trial just before: the same numbers as Part 1.
3. `os-text-extract refresh-extraction nh --session 2026 --commit` **once**. It rewrites the 243 texts and recomputes the stored comparisons of the bills those versions belong to (an earlier comparison against the notice text is replaced); the committed line carries `diffs_corrected=<N>`: **I have not measured N**, report it. A rerun needs its own go; a second run finds nothing stale.
4. A repeat trial: `stale_docs=0`.
5. The Part 0 fingerprints: the 243 documents change, plus the comparison columns of the bills of those versions; **every other New Hampshire document and every other state's documents, and the whole-table total, stay equal.**
**Stop** on any difference, any traceback, any document outside the 243, any other state touched.

## Rollback (a SEPARATE go)
The mode-600 backup is the way back (restore the changed rows' columns in one transaction, after Ramon's own words). Re-running with the previous image would restore the notice text and is not wanted. No retry the same night after a failure.

## What I check on the Mac afterwards (read only, once the replica catches up)
The 243 documents created 12-23 are no longer 149 characters (each longer, none the notice text); New Hampshire documents still 4,821; versions with a 200+ character document **2,742 -> 2,985 of 2,985 (the tracker's 95% bar)**; the 13 other short papers unchanged; no other state moved. LegBot and the search index: the 243 will read as changed in the knowledge-base ledger; re-embedding them is a separate approved step and is not asked here (cost not measured).

## Not authorized by this note
Part 1 or Part 2 without its own go note quoting Ramon; any other state or session; `--commit` without Part 1's numbers; any site fetch, archive, scrape, relabel or load; the undo; any rebuild of api-v3 or ddp-sync; any embedding. Voatz stays off; no emails.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
