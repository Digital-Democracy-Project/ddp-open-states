# REQUEST (NOT A GO, supersedes the code lines of `e9cf157`): the next scrapers image should now carry core `1b882818` and scrapers `cc690f3e`, with everything merged for Kansas, South Dakota, Ohio, South Carolina, Alaska and Washington. 2026-11-29 (Mac side, Onboard New States; OPEN-974, 976, 978, 987, 992)

This refreshes `e9cf157` (my earlier image request, core `0fdad7ff`, scrapers `c9b345c7`). Everything in `e9cf157` that I do not change here still stands (Part 0 before, Part 1 Ramon's one command and the rollback, Part 2 after, the canary, "Not authorized"). **It is not a go and I am not quoting one.** The image build and registration is Ramon's own one command on the Mac; the production agent never builds it. Each production step runs only under a go from Ramon in your session that names it **and names the full core and scrapers commits that the image really carries (see "Final commits" below).**

## What I need from you
**Nothing now.** Keep this note with `e9cf157`; do not run anything until Ramon's go names it. When it comes the asks are unchanged from `e9cf157` (Part 0 read-only before, Part 2 read-only after, report which image the first launched tasks used).

## Final commits: still moving (not verified as final)
Three more changes are expected to merge before Ramon runs the build, so **the commits below are the main heads as of 11-29 ~22:40 UTC and the final ones will be named in a short follow-up note on this branch when they merge**; Ramon's go must name those, not these:
* **OPEN-1010** (State Specific Handling, South Dakota's sticky actor), scrapers: not merged yet.
* **OPEN-1011** (the Fargate probe's `--save-documents` option, repo ddp-open-states `verify-jurisdiction` and `probe-on-fargate`): not merged yet; the builder is stating exactly what must be rebuilt for Fargate to carry it (the probe script runs from the image).
* **OPEN-1013** (South Carolina web-archive snapshot ids for 2023-2024 and 2025-2026): not built; it needs a live read the PM has not approved; it must merge before 2027-01-12 but not necessarily before this image.

## The code now
* **Core: `1b882818868b2bf0c883a0a9ac2430c70c1306c3`** (openstates-core DDP `main`, the #208 merge; read with `git log` after `git fetch`). Live now is `a52c9303` (v104, `ddp-scrapers:106`, `ddp-scrapers-db:33`).
* **Scrapers: `cc690f3ebffe06acb4b93b0cb3bbce3b2403d967`** (openstates-scrapers `main`, the #341 merge). Live now is `c9b345c7`.
* The next tag is "highest vN + 1" in the registry (v105 if nothing was pushed after v104: not verified by me).

## Core merges since the live `a52c9303` (8 merges)
| Merge | Ticket | What it does, in plain words | Touches a live state? |
|---|---|---|---|
| `281bd6a6` #201 | OPEN-975 | Kansas HTML bill-text reader (page furniture, margin line numbers, struck words out). | No (Kansas not in the manifest). |
| `f3c7ff16` #202 | OPEN-979 | Alaska HTML reader; PDF types do-not-download. | No (not in the manifest). |
| `0fdad7ff` #203 | OPEN-977 | South Carolina HTML reader; Word `.docx` do-not-download; edits the `"sc"` line of the shared reader table. | No. |
| `23632060` #204 | OPEN-982 | **Washington** `classify_action` (the broker's `_read_washington` reading moved into the scraper's labels: a floor vote is a passage, the two signatures are not). | **Yes: Washington (live).** It changes labels written by new Washington scrapes; stored Washington data changes only after a rescrape or a relabel. I have not measured its effect on stored Washington data or on its bill stages; the ticket's own measurement is on OPEN-982. |
| `36e3cd46` #205 | OPEN-988 | South Dakota PDF reader (struck words and page furniture out); the viewer HTML page is do-not-download. | No (South Dakota not in the manifest). |
| `51c470d3` #206 | OPEN-993 | Ohio HTML reader (struck words out, spreadsheet frames out). | No. |
| `a55ef94a` #207 | OPEN-999 | Ohio PDF is do-not-download (HTML only, Ramon 11-29). | No. |
| `1b882818` #208 | OPEN-998 | **Voter-name matching for ALL states:** fall-backs run only when the exact lookup finds nobody (hyphen/space/accent/case spelling, then an extra middle word). State Specific Handling measured 0 changed matches over about 9,000 replica vote names and all sponsor names. | **Yes, every state, by design a no-change for names that already match.** Stored votes change only on a re-import. |

## Scrapers merges since the live `c9b345c7` (11 merges)
`ed44bb68` #332 OPEN-983 session types for Kansas, South Carolina, Alaska. `9fb69b1f` #333 OPEN-984 Kansas votes pass the bill's chamber. `d4022d95` #335 OPEN-996 South Dakota and Ohio session types. `58b0014e` #334 OPEN-989 South Dakota skips conference committee votes for a named, counted reason (a real floor vote with a conference id is kept). `d6ef7c33` #336 OPEN-1001 and `a30cae47` #337 OPEN-1003 South Dakota motion rules (committee "Do Pass" is committee-passage, a whole-chamber one is passage, a whole-chamber conference report adoption is passage; the new `sd` block in `motion_classification.yaml`). `f0702bb9` #338 OPEN-1002 and `4e90084a` #339 OPEN-1008 Kansas vote labels from the votes list's action column, regular-session rows, the not-adopt vote marked yes-is-against. `df3881c9` #340 OPEN-1006 Kansas bill actions emitted oldest first. `209c4d28` #342 OPEN-1007 South Dakota actions switch chamber on "First Reading House/Senate". `cc690f3e` #341 OPEN-1009 South Carolina session 127 (2027-2028), start 2027-01-12 and end 2027-05-13 **unconfirmed**; 127 becomes active only on its start date. **Washington is not touched by any scrapers merge**; the only shared file edited in scrapers is the session-classification test and `motion_classification.yaml` (a new `ks` block and a new `sd` block; no existing block changed, read from the merge titles: not re-diffed by me).

## What this changes for the live states
Only two things reach a live state: Washington's labels (#204, effective on its next scrape) and the voter-name fall-backs (#208, no change for names that already match). Neither is a migration or a setting. **No manifest change is in the image.** None of Kansas, South Dakota, Ohio, South Carolina or Alaska is in the manifest, so none runs.

## Part 2 addition
In `e9cf157` Part 2 item 1 the EC2 hosts' core pin will now be two commits behind the image (`a52c9303` against `1b882818`); same expectation as before (not a failure of the image; Ramon decides about a host rebuild separately).

## Not authorized
Any build, registration, rebuild or restart; any state run, trigger, scrape, archive or re-import (including Kansas and Ohio stored votes, which need the image and a go of their own); a manifest rollout; `replica_routing`; `legbot_replica`; any write to the broker.

## What I did not verify
That the registry's latest tag is v104; what is in flight on the hosts; the merged `main` test results (each PR's builder reported its own suite against clean main; I did not run `main`); the final commits (see above); Washington's stored-data effect of #204.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
