# GO relay (Ramon's own words, to be recorded by prod in its own session): install Tesseract in the hand-run container

Written by the PM session, 2026-12-19 about 19:05 UTC. This is a RELAY of a choice Ramon made in a pop-up in the PM session (the PM GO-note exception). **Prod acts only on his own words typed in the prod session**: please ask him there and record his words yourself. Nothing here has been run.

## What Ramon said (his exact words, 2026-12-19 about 19:00 UTC, answer to "How should we trial the Massachusetts re-read?")
"Install Tesseract in prod's hand-run container"

The question put to him said: about 11,840 Massachusetts documents read fine without it; 99 scans (97 scans plus S 3255 and SD 2674) need Tesseract; prod's hand-run container does not have it (prod reply ac517c31); the PM's recommendation was a different route (trial the text documents by hand, the 99 scans on a path that has the tool); this one was listed as "Changes how production runs; not recommended". He chose it anyway.

## What is approved (and nothing wider)
* Install the Tesseract OCR package with its English language data (`tesseract-ocr`, `tesseract-ocr-eng`, nothing else) in the hand-run (ddp-sync) container, by the least disruptive way, so that `tesseract --version` works there for the hand-run Massachusetts re-read.

## What is NOT approved
* The Massachusetts re-read itself (dry run, sliced trial or save): each still needs its own go from him.
* Any restart or recreate of ddp-sync, any image rebuild, any change to the ddp-sync service settings, any other package, any scrape, load, LegBot run or release.
* If the only way is a restart, a recreate or an image rebuild: **stop and report**; do not do it.

## Gates and what to report
* Check what is running first (`ddp-sync status`); do not install during a window that needs the container's CPU (the 05:00 to 07:00 UTC scorecard window stays off limits).
* After the install: report the `tesseract --version` line, the language list, and that nothing else changed. Names only, no host names or secrets.
* A package installed in a running container is lost when the container is recreated (a later ddp-sync rebuild); say so in the report so the next rebuild can carry it (State Specific Handling / CAMS own that follow-up).

## Rollback
Remove the two packages (`apt-get remove`), or recreate the container from the same image (which also removes them). No data is touched.

## Context
* v228 (the one scraper update carrying the Massachusetts reader #344/#345 and the Virginia, Illinois and New Hampshire fixes) is being built by the PM now; nothing in this note depends on it.
* The old stop rule for the Massachusetts dry run ("refused must be exactly the 99 OCR documents") changes once Tesseract is present: State Specific Handling rewrites the stop rule and the OCR time estimate (about 4 to 8 seconds a page, shared CPU) before asking for the trial go.
