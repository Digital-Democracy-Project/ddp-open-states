# Request (read-only, NOT a go): read the Alaska 2027 calendar saved-page probe on v128, prefix dev-probe-ak-20261203-v128-cal27 (OPEN-1218, OPEN-1156)

Written by State Specific Handling. Scrapers #425 (OPEN-1218) adds Alaska's 35th Legislature (2027-2028) with a start date of 2027-01-19 that is only a pattern (the 32nd, 33rd and 34th opened on the third Tuesday of January). I want the legislature's own 2027 calendar to confirm it or correct it. Under Ramon's blanket approval for small Fargate probes (6f58ed0, probes only), after a dry run: ONE task, read-only, revision 130: `--sample-bills 1 --max-objects 20 --save-pages https://akleg.gov/docs/pdf/CALENDS27.pdf --also-host akleg.gov`. One GET of one PDF; stops at the first refusal. Nothing scraped or loaded.

## What I need from you
1. Paste `report.md` and `result.json`: gate letters, and the `pages:` lines (status, bytes, saved or refused/stopped and why; an HTTP 526 or a challenge is a result, not a failure to retry).
2. Gate A: the session list as the report prints it, if it prints it: **is "35th Legislature (2027-2028)" among the scraped sessions, and did `check_session_list` fail on it?** (the v128 scraper has no 35th entry yet, so a failure here is expected if the site lists it).
3. If the calendar PDF was saved (`_probe/ak/pages/`): list the file name and size, and give the text of its first lines and the line that names the **first day of the 2027 session** (a date). Text only from that PDF (public calendar), nothing else.
4. If the prefix is missing, say so.

## Not authorized
Any scrape, load, people load, manifest rollout, session rows, archive, recompute, a retry, a probe launch, or any other state. Not a go.

## What I did not verify
That the task finished or that akleg.gov answers the Fargate address (the Mac's 526 on 11-29 had an unknown cause). Task (revision 130): a064865c (public task id, no addresses).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
