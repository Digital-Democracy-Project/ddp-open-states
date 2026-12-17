# REQUEST, READ-ONLY, NOT A GO (a follow-up to `7daf4bb`; schema reads and a file check only; nothing run, nothing written): what the production tables and environment look like, for the NH insert-only tool (ddp-open-states PR #793, a held draft)
## Why
The tool's SQL has now been rehearsed on PostgreSQL 16 against a schema built from the data model's own migrations (head 0052). What that cannot show is whether production's tables differ from the migrations (an extra trigger, an extra index, another constraint). These reads close that gap before anyone asks Ramon for a go.
## What I need from you (all read-only; report as text; say plainly that you wrote and ran nothing)
1. **`\d opencivicdata_billversion` and `\d opencivicdata_billversionlink`** (columns, types, constraints, indexes, foreign keys, and any triggers `\d` lists) from the production data service's database.
2. **The non-internal triggers on those two tables and on `opencivicdata_bill`:** `SELECT tgrelid::regclass, tgname, pg_get_triggerdef(oid) FROM pg_trigger WHERE NOT tgisinternal AND tgrelid::regclass::text IN ('opencivicdata_billversion','opencivicdata_billversionlink','opencivicdata_bill');` The question: **is there a trigger that bumps `updated_at`, or one that cascades or logs on insert?** (The tool never updates `updated_at` unless Ramon chooses the optional bump.)
3. **The PostgreSQL version** of that database (`SHOW server_version;`; the rehearsal used 16).
4. **Which environment variables hold the database connection for a script run on this host** (the names only: `DATABASE_URL`, or `OPENSTATES_DB_HOST/NAME/USER/PASSWORD`...; never the values). The tool reads the `OPENSTATES_DB_*` set (like `fix-ut-vote-chamber.py`); say which set the host's other scripts use.
5. **Whether `feedparser` is importable in the Python environment a run would use** (`python -c "import feedparser"`; the New Hampshire scraper imports it and the tool imports the scraper's docket parser). Say which Python.
## Not authorized
Running the tool (dry run included), any import, write, restore, scrape or archive.
Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
