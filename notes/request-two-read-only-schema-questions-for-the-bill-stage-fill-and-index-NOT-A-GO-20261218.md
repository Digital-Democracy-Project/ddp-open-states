# REQUEST (READ ONLY, NOT A GO; nothing to run, nothing to write): two schema questions before the bill-stage fill and the stage_group index are asked for (core #330 / #332; OPEN-1748 family, BROKER-539)

## What I need from you
Please read once, read-only, and answer as text (names and counts only; no connection strings, hosts or keys). Thank you for `f9a01bbe` (stage counts on RDS identical to the Mac copy: 7,446 of 248,209), which confirms my fill table.
1. **Is there ANY trigger, rule, default or generated column on `opencivicdata_bill` on RDS that stamps `updated_at` (or any other column) when ONLY the four stage columns (`stage`, `stage_number`, `stage_group`, `stopped_in`) change?** Names only (the trigger names and the columns they set, from the catalog's trigger list and the column defaults). The fill tool itself writes only those four columns and leaves `updated_at` alone (code and tests; not yet checked against RDS), so this decides whether a fill would make every filled bill look "updated" to readers of `updated_since`.
2. **If core's `0054` (an index on `stage_group`, built `CONCURRENTLY`) exists on RDS only, does `compare-schema.sh` (or any other structure check you run) flag a missing INDEX on the Mac copy?** My reading is that sync-structure copies columns and indexes of new tables only, not an index on an existing table, so the Mac copy would simply not carry it; I ask because a structure check that reports it as drift would need to be told. If you do not know, say so; do not run anything new to find out.
Say plainly that you wrote and ran nothing.

## Not authorized
The fill, the index, any migration, any trigger or schema change, any scrape or restart, anything on the Mac copy. This note asks for information only. Voatz off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
