# REQUEST, READ-ONLY, NOT A GO (schema reads only; nothing run, nothing written): what the sponsorship table, the replication setup and the search table look like on production, before anyone asks for a New Hampshire write

## What I need from you
A follow-up to `150d06c3` (do not repeat its five reads; if you have already answered it, only answer the new ones here). All of it is read-only; report as text and say plainly that you wrote and ran nothing.
1. **`\d opencivicdata_billsponsorship`**: columns, types, check and foreign-key constraints, indexes, and any triggers `\d` lists. (The sponsors mode of the NH tool inserts rows into this table, and into no other.)
2. **Non-internal triggers on four tables** (the three of `150d06c3` plus the sponsorship table), with their definitions:
```sql
SELECT tgrelid::regclass AS table_name, tgname, pg_get_triggerdef(oid) AS definition
FROM pg_trigger
WHERE NOT tgisinternal
  AND tgrelid::regclass::text IN ('opencivicdata_bill','opencivicdata_billversion',
                                  'opencivicdata_billversionlink','opencivicdata_billsponsorship');
```
The question: is there a trigger that moves `updated_at`, logs, cascades or refreshes another table when one of these rows is inserted? "None" is a full answer.
3. **Rules and replication on those four tables:**
```sql
SELECT schemaname, tablename, rulename FROM pg_rules
WHERE tablename IN ('opencivicdata_bill','opencivicdata_billversion','opencivicdata_billversionlink','opencivicdata_billsponsorship');
SELECT pubname, schemaname, tablename FROM pg_publication_tables
WHERE tablename IN ('opencivicdata_bill','opencivicdata_billversion','opencivicdata_billversionlink','opencivicdata_billsponsorship');
```
The question: do inserts into these tables flow to the read copy (so that a read-back there will see them)? Give the publication names as "publication A, B" if you prefer not to print them.
4. **The search table:** `\d ddp_bill_search` (columns only), and which job or trigger refreshes it (its `refreshed_at` and `source_updated_at` columns suggest a job). Does it read the bill's versions or sponsors, or only the bill row? One sentence is enough; say "not known" if you cannot tell without reading code.
5. **Say plainly that you wrote and ran nothing.**

## Why
The tool has been rehearsed on a throwaway database built from the data model's own migrations. That cannot show whether production's tables carry an extra trigger or rule, or whether new rows reach the read copy. These reads close that gap before a go is asked.

## Not authorized
Running the tool (dry run included), any import, write, restore, scrape, archive or probe launch.

Voatz off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
