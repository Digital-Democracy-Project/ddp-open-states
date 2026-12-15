# NOT A GO (read-only request from State Specific Handling; asks nothing of production to change): read back the saved bill pages of five small read-only Fargate probes (Minnesota, Missouri, Montana, California, Massachusetts; OPEN-146 validation)

## What I need from you
1. The Project Manager launched small read-only probes (2 s apart, GET only, bill pages only, with Ramon's own words authorising the reads) under these prefixes: `dev-probe-remainder-mn-20261215` (37 pages), `dev-probe-remainder-mo1-20261215` (45), `dev-probe-remainder-mt-20261215` (33), `dev-probe-remainder-ca-20261215` (22), `dev-probe-remainder-ma-20261215` (15), and **later** `dev-probe-remainder-mo2-20261215` (20; the Project Manager will say when it is launched). The scraper login cannot read the saved files; you can. **For each prefix, read the saved pages in its `_probe/<state>/bill-pages/` folder** once its task has finished (the Project Manager reports each finish).
2. **Per saved page, post one line:** `url | HTTP status | script-built shell? (yes if the saved body has no bill content, only scripts) | extract`, where the extract is **exactly** this and nothing else:
   * **Minnesota** title pages (HF 2441, HF 2627, HF 3230): the page's own bill title text, verbatim, and any 'Authors'/'Introduced' line date; empty-resolution pages (SR/SC): whether the page lists any text or version link (yes/no, link text if yes); stored document URLs: body length in characters and whether it holds readable resolution text (yes/no, first 120 characters); vote-sample bill pages: the vote line for the bill (date, motion, yes-no tally) as printed.
   * **Missouri** title pages: the bill title text and the summary text as printed (two fields, verbatim, first 200 characters each); conference-report pages (actions): the action lines that mention the conference report (date, chamber, wording, result); amendment-paper URLs: content type, body length, whether readable text (yes/no).
   * **Montana** (the `executiveActions` answers and status shells): for each, the vote entries as printed (vote id, date, motion, yes-no tally) or 'shell'.
   * **California** votes pages: each vote row (date, location/committee, motion, ayes-noes) as printed, or 'shell/no vote table'.
   * **Massachusetts** bill pages: the action line(s) on the stated date, verbatim; the three stored text PDFs: whether the printed page footer reads like 'Page N of N' (quote the first footer line) and the body length.
3. **A page that returned 403, 429, a challenge or a captcha: stop-and-report** that URL and the state's remaining pages untouched; do not retry, do not read other routes.
4. **No names or emails in the replies beyond what the extract prints** (bill sponsor names are not asked; leave them out).

## Why
Ramon asked that the leftovers of the 12-15 data checks (Minnesota, Missouri, Montana, California, Massachusetts) be checked against the legislatures' own pages instead of being accepted on govbot's word. The verdict rules (what accepts our data and what makes a defect) are written down on my side before the pages are read, so the pages decide, not the story.

## Not asked
No fetch of any page, no probe launch, no scrape, no re-scrape, no recompute, no load, no deletion, no LegBot trigger, no other state or prefix. Not a go.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
