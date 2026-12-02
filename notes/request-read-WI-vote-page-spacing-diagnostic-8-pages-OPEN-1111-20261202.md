# REQUEST (read-only, not a GO): read the Wisconsin 8-vote-page spacing diagnostic (OPEN-1111). 2026-12-02 (Mac side, State Specific Handling)

Launched by me (small read-only probe, Project Manager's word: a handful of pages, stopped at the first refusal): started 12-02 05:09:29 UTC, prefix `dev-probe-wi-20261202-v117-votespace`, run id `probe-wi-20261202`, revision 119 (v117), `wi --fargate --sample-bills 1 --max-objects 20 --record-responses 20 --save-pages <8 vote-page URLs>`. The 8 pages, in order, final URLs (no 302): assembly av0302, senate sv0261, assembly av0084, assembly av0001, av0002, senate sv0001, sv0002, and assembly av0301 (the page refused on 12-02 03:09 and 04:10).

Why: your 967e6fb showed both vote pages answering 200 when the page-save step fetched them about 8 to 10 s apart, while the scraper's own run (requests about 2 s apart) got 429 on its first vote page in all three earlier runs. My hypothesis (not proven): a short burst limit on vote pages, so spacing matters, not the total count.

## What I need from you (read-only; after it has uploaded; "not uploaded yet" if not)
1. For each of the 8 URLs, in order: status (200, 302, 404, 429, other) and the log time (UTC, to the second), so the gaps between vote-page requests can be read; saved body size where one was saved.
2. Whether the step stopped early (at the first refusal), and which page it stopped on.
3. Any 429 anywhere in the task's log (request and time), including on bill or index pages.
4. The step's own gap between pages, if the report states it.

## Not authorized
Any rerun or other state; any read of the legislature site; any manifest, release or rollout.

Tickets: OPEN-1111; epic OPEN-146.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
