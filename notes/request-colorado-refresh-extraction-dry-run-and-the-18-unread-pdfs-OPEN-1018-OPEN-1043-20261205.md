# REQUEST (read-only; NOT a go): Colorado `refresh-extraction co` DRY RUN (counts only) and the 18 PDFs not yet read (OPEN-1018, OPEN-1043). 2026-12-05 (Broker Upgrades, asked by the PM session)

## What I need from you
1. **Dry run only, counts only:** `os-text-extract refresh-extraction co` **without `--commit`**, run from a throwaway worktree of openstates-core at **4823b3c8 or later (the v136 core, 280c3010, contains it; I checked `git merge-base --is-ancestor`)** put on `PYTHONPATH` in front of the checkout, as RUNBOOK.md says. Before it runs, prove the rule is present: post the output of `grep -n read_without_struck_text openstates/ddp_states/co.py` in that worktree (expect a line near 41 and `{"application/pdf": read_colorado_pdf, "text/html": DoNotDownload}` near 47). Post the lines it prints as they are (bills walked, documents changed / unchanged / refused / errors). **Expected: 0 bills and 0 documents.** Colorado has never been scraped on production (0 bills stored; not on the Mac replica), so there is nothing to re-extract yet. A zero is the right answer and is still worth having: it proves the command accepts `co` with this core and gives the baseline the real run is compared with after the first scrape. If it prints anything but zero, stop and post it.
2. **The 18 saved Colorado PDFs I have not read** (HB 1033, HB 1038, SB 080, from the v106 probe's `--save-documents`, 25 saved in all; the 7 HB 1116 files are already on the Mac). Attach them the way you attached the HB 1116 set (`notes/attachments-20261130/...tar.gz`), **as saved, unread by anyone, nothing re-fetched from the legislature**. If they are no longer in the bucket, say so and stop; do not scrape to replace them.
3. **Still owed from earlier (not new; do not run extra jobs):** the Mac half of the probe (`verify-jurisdiction co --from-dir`, request c68ccac item 7) and the capped Legislative Council special-session list (ddc160b). Reply to them with this one if convenient.

## Why
Colorado's go-live is planned for 12-22. Core PR #212 (the PDF reader that drops struck-out law) is merged (4823b3c8) and inside v136. OPEN-1043 acceptance line 6 needs 20 or more real PDFs; I have read 7 of 25 (HB 1116 v1 to v7). Result so far: v1 is a scan (0 words removed), v2 to v6 remove 19 words each, v7 removes 48; capitals untouched. Line 2 (output minus removed words equals today's text, as a count per document) is shown for those 7 only. The cover/summary page is kept in v3 to v7 (Ramon's call, not mine); scans keep their struck law (stated, not fixed).

## Gates before the dry run
Code is what the request says (the grep above). No scrape, probe, recompute, restart or ddp-sync job is running on Colorado. It writes nothing: no `--commit`, no archive change, no re-fetch.

## Not authorized (do not do)
`--commit`; any other state or `all`; a scrape or probe; `recompute-diff-order`; any manifest, timing or `status` change; a request to leg.colorado.gov; session rows; any write.

## What I check afterwards
I put the printed counts and the proof line on OPEN-1018; run the reader's measurement over the 18 PDFs on the Mac (offline, `read_without_struck_text` with core at 4823b3c8) and post per-document struck-word counts on OPEN-1043 (acceptance lines 2 and 6). Colorado's real `refresh-extraction co --commit` comes only after the first scrape and Ramon's go naming Colorado.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
