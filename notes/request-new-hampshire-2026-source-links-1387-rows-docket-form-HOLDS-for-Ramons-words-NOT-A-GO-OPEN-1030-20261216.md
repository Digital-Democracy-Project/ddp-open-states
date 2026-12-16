# REQUEST (NOT A GO; HOLDS for Ramon's own words in the prod session): fix the source link of the 1,387 New Hampshire 2026 bills (OPEN-1030)

## What I need from you
1. **Nothing now except to hold this.** It is a production DATA write and needs Ramon's own words naming OPEN-1030; the PM relays his answer only as context. When his own words are recorded, run the steps below in order. **First search your earlier notes** (your `54b72e12` read the 2026 New Hampshire source pages: empty shells; the docket form is real).
2. Until then, only the read-only parts (baseline, dry run, sample read of 3 to 5 docket URLs under rule 18) are fine to run and report; the backup file and the write are not.

## Why
New Hampshire's stored 2026 source links open empty pages (`billinfo.aspx` shells, or the generic `advanced.aspx`). Scrapers PR #661 fixes NEW bills only (merged; in image v214). The 2026 rows cannot be re-scraped (the dump now holds only 2027 rows), so a one-time data fix is the only way to correct them.

**What it does:** sets each 2026 NH bill's single source link to its LSR docket page, `https://gc.nh.gov/bill_status/legacy/bs2016/bill_docket.aspx?lsr=<lsr>&sy=2026&sortoption=&txtsessionyear=2026`, built from the bill's stored LSR. Today those links are dead pages: `billinfo.aspx?id=N&inflect=2` (empty shells for 2026, per prod `54b72e12`) or the generic `advanced.aspx`. PR #661 (OPEN-1030) changes NEW bills only, and is **OPEN, not merged (VERIFIED, gh)**.

**Kind: CHANGES PRODUCTION DATA (data service database, table `opencivicdata_billsource`, `url` only). A production DATA WRITE needing Ramon's OWN go in the prod session.** No tool exists for it (VERIFIED: the broker session tool writes broker rows only; I found none for the data service): it is a hand SQL statement by the prod agent. Ticket to name in the go: OPEN-1030.

**Table shape (VERIFIED, Mac copy):** `opencivicdata_billsource(id uuid pk, note varchar(300), url varchar(2000), bill_id varchar(45) fk -> opencivicdata_bill)`; no timestamp column; no non-internal trigger on it. The LSR is in `opencivicdata_bill.extras` (jsonb) under the key **`LSR`**, e.g. `{"LSR": "2206", "_code": ""}`; all 1,387 are 4 digits and distinct. Exactly one source row per NH bill (1,441 bills, 1,441 rows). Chosen set: the NH jurisdiction (`ocd-jurisdiction/country:us/state:nh/government`) and session identifier `2026`.

**Baselines (VERIFIED, Mac copy 12-16 18:48 UTC):**
| Session | Current source kind | Bills / rows |
|---|---|---|
| 2026 | `https://gc.nh.gov/bill_Status/billinfo.aspx?id=<n>&inflect=2` | **1,155** |
| 2026 | `https://gc.nh.gov/bill_Status/advanced.aspx` | **232** |
| 2026 | docket form | 0 |
| 2027 | billinfo / advanced | 44 / 10 (54 rows) |

**The 54 2027 bills: leave them out (recommendation).** Reasons: the 2027 dump has rows, so the next NH run rewrites them with #661's value once #661 is merged and in an image (INFERRED from the PR text); 9 LSRs are shared between 2026 and 2027, so a 2027 URL needs `sy=2027` (the SQL below takes the year from the session, so it is right if included); and the docket form for 2027 is UNKNOWN (prod read 3 bills, all 2026). If Ramon wants them now: the same statement with `'2027'` and expected 54, as a second step.

**Gates (before the write):** Ramon's own words (the 2026 set only); ticket OPEN-1030 named; restore time recorded; no NH run in flight and no ddp-sync job in the last 10 to 12 minutes (New Hampshire's scheduled run starts 12:00 UTC); the sample read of 3 to 5 docket URLs (rule 18, no go) showing real pages, one of them a carryover; the Mac-copy baseline numbers above equal the prod agent's own read of the same SELECT.

**Steps (placeholders; `<DATA_DB>` = the data service database; read-only first):**
1. **Baseline (read only):**
   ```sql
   select ls.identifier,
     case when s.url like '%/billinfo.aspx?id=%' then 'billinfo'
          when s.url = 'https://gc.nh.gov/bill_Status/advanced.aspx' then 'advanced'
          when s.url like '%/bill_docket.aspx?lsr=%' then 'docket' else 'other' end kind,
     count(*)
   from opencivicdata_billsource s
   join opencivicdata_bill b on b.id = s.bill_id
   join opencivicdata_legislativesession ls on ls.id = b.legislative_session_id
   where ls.jurisdiction_id = 'ocd-jurisdiction/country:us/state:nh/government'
   group by 1,2 order by 1,2;
   ```
   Expected: `2026|advanced|232`, `2026|billinfo|1155`, `2027|advanced|10`, `2027|billinfo|44`, no docket, no other.
2. **Backup of the old values (the SELECT, saved to a file):**
   ```sql
   \copy (select s.id, s.bill_id, b.identifier, b.extras->>'LSR' as lsr, s.note, s.url
          from opencivicdata_billsource s
          join opencivicdata_bill b on b.id = s.bill_id
          join opencivicdata_legislativesession ls on ls.id = b.legislative_session_id
          where ls.jurisdiction_id = 'ocd-jurisdiction/country:us/state:nh/government'
            and ls.identifier = '2026' order by s.id) to '<BACKUP_DIR>/nh-2026-sources-before-<DATE>.csv' csv header
   ```
   Check: **1,388 lines (header + 1,387)**; record the file's checksum in the report.
3. **Dry run (read only):** count and the first 5 old -> new pairs (INFERRED to be the right shape; I ran this SELECT on the Mac copy and it returned 1,387 rows; the first pair is `CACR 10 | ...billinfo.aspx?id=1732&inflect=2 -> ...bill_docket.aspx?lsr=2528&sy=2026&sortoption=&txtsessionyear=2026`):
   ```sql
   select b.identifier, s.url as old_url,
     'https://gc.nh.gov/bill_status/legacy/bs2016/bill_docket.aspx?lsr=' || (b.extras->>'LSR')
       || '&sy=' || ls.identifier || '&sortoption=&txtsessionyear=' || ls.identifier as new_url
   from opencivicdata_billsource s
   join opencivicdata_bill b on b.id = s.bill_id
   join opencivicdata_legislativesession ls on ls.id = b.legislative_session_id
   where ls.jurisdiction_id = 'ocd-jurisdiction/country:us/state:nh/government'
     and ls.identifier = '2026' and (b.extras->>'LSR') ~ '^[0-9]{4}$'
   order by b.identifier limit 5;   -- and the same FROM/WHERE with select count(*): expected 1387
   ```
   Also expected: 1,387 distinct new urls (VERIFIED on the Mac copy).
4. **The write, one transaction, with the row-count assertion:**
   ```sql
   \set ON_ERROR_STOP on
   begin;
   do $$
   declare n int;
   begin
     update opencivicdata_billsource s
        set url = 'https://gc.nh.gov/bill_status/legacy/bs2016/bill_docket.aspx?lsr=' || (b.extras->>'LSR')
                  || '&sy=' || ls.identifier || '&sortoption=&txtsessionyear=' || ls.identifier
       from opencivicdata_bill b, opencivicdata_legislativesession ls
      where b.id = s.bill_id and ls.id = b.legislative_session_id
        and ls.jurisdiction_id = 'ocd-jurisdiction/country:us/state:nh/government'
        and ls.identifier = '2026' and (b.extras->>'LSR') ~ '^[0-9]{4}$'
        and (s.url like '%/billinfo.aspx?id=%' or s.url = 'https://gc.nh.gov/bill_Status/advanced.aspx');
     get diagnostics n = row_count;
     if n <> 1387 then raise exception 'expected 1387 rows, updated %', n; end if;
   end $$;
   -- check inside the transaction: then commit only if it reads docket 1387, billinfo 0, advanced 0 for 2026
   -- (the baseline SELECT of step 1; 2027 rows unchanged 44 and 10)
   commit;      -- otherwise: rollback;
   ```
   An error rolls everything back (nothing half-written). A second run updates 0 rows and so stops itself.
5. **Expected after (the baseline SELECT again):** `2026|docket|1387`; `2027|advanced|10`, `2027|billinfo|44`; no 2026 billinfo/advanced; one source row per bill still (1,441 bills, 1,441 rows); the sample of 5 pairs equals the dry run.
6. **Way back:** load the saved file into a scratch (temporary) table and put the old values back by id, same assertion:
   ```sql
   begin;
   create temp table nh_src_old (id uuid, bill_id text, identifier text, lsr text, note text, url text);
   \copy nh_src_old from '<BACKUP_DIR>/nh-2026-sources-before-<DATE>.csv' csv header
   do $$ declare n int; begin
     update opencivicdata_billsource s set url = o.url from nh_src_old o where s.id = o.id;
     get diagnostics n = row_count;
     if n <> 1387 then raise exception 'expected 1387, got %', n; end if; end $$;
   commit;
   ```
   Own go. The restore time (gate) is the deeper way back.
7. **Side effects. Known (VERIFIED, code read):** the broker asks the data service for `include=sources` per request (`openstates_api.py`), so it holds no copy of the link that needs fixing; ddp-next shows a legislature page from `bill.sources` (`legislaturePageUrl`: the latest version's file, else the first real source page), so for the 232 with no text the docket link becomes the visible "legislature" link; for the others the text file is still preferred. The table has no timestamp and the bill's `updated_at` is not touched, so consumers that pull "changed since" will not re-pull these 1,387 bills (no flood) and see the new link when they next read a bill. **INFERRED:** the next 2026 re-scrape (none is possible today) would write the same value once #661 is live. **UNKNOWN:** any api-v3 response cache (stale link until it expires); whether the bill archive or LegBot reads the source URL; whether the docket pages stay reachable for all 1,387 (3 bills read by prod).
8. **What I check on the Mac copy afterwards:** the baseline SELECT (expected rows above), the 5-pair sample, distinct-url count 1,387, one row per bill; replication lag is small (the Mac copy followed to within an hour today).
9. **Not authorized:** the 2027 rows (unless Ramon says so); any other state or table; touching `opencivicdata_bill`, versions, actions or sponsors; a scrape or re-import; any second statement not shown here; any change after a failed assertion except the rollback.

**The line for Ramon's go (one sentence):** "The prod agent may, in one transaction that stops itself unless exactly 1,387 rows change, set the source link of every 2026 New Hampshire bill to its LSR docket page (backup file first, 2027 bills left alone)."

**Expected final report (counts/lines):** the baseline lines before and after, the backup file's line count and checksum, the dry-run count and the 5 pairs, the transaction's outcome (committed with 1,387 rows or rolled back), and the Mac-copy read-back I will do afterwards.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
