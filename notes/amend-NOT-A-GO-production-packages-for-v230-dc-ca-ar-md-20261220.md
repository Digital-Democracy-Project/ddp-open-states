# AMENDMENT (NOT A GO): my four production packages, re-read against the registered scraper image v230, 2026-12-20

**NOT A GO. Nothing here is approved.** Every run in the four packages named below still needs Ramon's own words in the prod session, part by part. His "Build v230 now" answer built and registered an image; it is not a go for any state run. This note changes no step, gate or stop rule; it only fixes the names and numbers and says what registering v230 changed. Read-only review from the repo copies; nothing was run on production.

Packages (all on this branch, all still NOT A GO):
* D.C.: `request-NOT-A-GO-dc-scrape-and-controlled-load-for-new-vote-keys-open-1761-20261219.md`
* California: `request-NOT-A-GO-ca-scrape-with-skipped-vote-log-open-1760-20261219.md`
* Arkansas (Part A restale papers, Part B 2026S1 import): `request-NOT-A-GO-ar-restale-papers-way-a-and-2026s1-import-open-1762-20261219.md`
* Maryland: `request-NOT-A-GO-md-rescrape-with-697-vote-key-check-20261219.md`

## 1. Names and numbers to read as v230 (replace v229 wherever a package says "needs v230", "the registered v229" or "a later image")

* Scrapers image `v230`, digest `sha256:283aea8a96f6e18f41c444292ead6bb81ab62b39d6da89a2abbe67b0fbadbf71`; task definitions `ddp-scrapers:227`, `ddp-scrapers-db:154`.
* California family: image `ca-v230`, digest `sha256:ec673ece1251c5ffc95b081df10c675f7d0960a9896931ae599dea05c14416be`, task definition `ddp-scrapers-ca:117` (the California note's "revision after 116" = 117).
* Scrapers commit in the image: main `a34cf7c8a54f0680b2126a1e6c9453e63ab0b801`. Core commit: `92b0695eb27af84d8202583bd38161572a48c7b2`. (v229 was scrapers `3f266ce7`, core `d4e7c1ea`; 226 / 153 / 116.)
* Where a gate says "the first `scraper image:` line shows scrapers X or later": the image prints only its core commit (the v230 report says so), so for the scrapers side compare the digest and the revision number above, and the core line must read `92b0695e`.

## 2. Does v230 contain each dependency? (merge-base checks in the fork checkouts)

| Package | Dependency | In scrapers `a34cf7c8` / core `92b0695e` |
|---|---|---|
| D.C. | scrapers #694 `6adeae37` (vote keys) | YES |
| D.C. | core #347 `d52937f2` (B 26-0663 budget tables) | YES (core) |
| California | scrapers #695 `1a599781` (skipped-vote log line) | YES |
| Arkansas Part B | scrapers #698 `5384d4d9` | YES |
| Maryland | scrapers #697 `2640fc8b` (roll-call date) | YES |

Core `d4e7c1ea..92b0695e` is core #346 to #354 (WV amendment reader, D.C. tables, OK outcome line, IA OCR flag, RI header line, WV/MN words run together, CT effective-date table, MS stale same-text row, NH archive pace). I diffed it: **no change** under the vote importer, to `dedupe_key` handling, to `recompute-diff-order`, or to the archive. Two changes can touch our packages: the D.C. table reader (#347, wanted) and the stale-documents rule (#353, below, section 5).

## 3. Which packages need api-v3 or ddp-sync on core `92b0695e`?

**None of the four, as far as their own steps go.** D.C. and California load on the scrape task itself (`load_on_fargate: true` in the manifest), so they use the image's core; the hand-run D.C. text steps use a throwaway core copy, and `92b0695e` contains #347 (the packages say "d52937f2 or later"). api-v3 and ddp-sync stay on `d4e7c1ea` (the v230 report says they were not moved). The core-pin drift check failing until they move is a separate matter for Ramon's own words; I do not know whether the prod agent's gates treat that failure as a stop, so a gate that does should be read as a stop, not worked around.

## 4. Where a package assumed v229, or v229 behaviour (the PM asked)

* **D.C. note:** says the registered v229 "does NOT have #694" and that Part 1 needs a newer image. Now true the other way: v230 has #694. **The scheduled D.C. run now re-keys all 1,975 votes by itself, before the controlled load and before the baselines are taken.** The manifest has no per-state timing entry for D.C., so it falls to the default (weekly, Sunday 02:00 UTC; next 12-27), and `cadence_escalation: true` lets ddp-sync raise it to nightly at the same hour, which could make the next run **12-21 02:00 UTC**. I cannot read the effective cadence (it lives in Redis); the prod agent can, read-only. What that run does: every vote is created with its key, the bill's old keyless votes go, and the broker re-links changed votes by bill + chamber + date. If the broker cannot match, it creates new Motion rows; the broker code has no general pruning of stale Motion rows (my grep found none), so a rising D.C. Motion count is the signal. Options for Ramon: (a) take the Part 1 baselines (1,975 votes unkeyed, broker D.C. Motion counts) read-only before the next scheduled run, let that run be the keyed run, and use the package afterwards as the check; (b) give his own words for the controlled run before that hour; (c) have the schedule held, which is a production change and his decision. My recommendation is (a), because the controlled run would do the same work.
* **California note:** said a `ca-v<N>` image was still to be built. It is built (`ca-v230`, revision 117). A scheduled California run now adds only the summary line (#695 is logging only): harmless. The one-off with `sessions=20252026` is still its own go.
* **Maryland note:** said v230 was HELD by the PM. It is registered. **The scheduled Maryland run now runs #697 unattended** (same default cadence unless escalated): the roll-call `start_date` moves on about half of the roll calls, and the loader removes events it did not re-save. My vote-key check found no duplicate risk in core (events are found by `dedupe_key` alone), but I had not checked the broker side: it matches a vote by bill + chamber + date first, and I found no lookup by the vote's id first, so a moved date can create a second Motion row for a vote already stored. Unverified until read: the prod agent's Part 0 read of Maryland's Motion counts and schedule should be done before the next scheduled run, and a rising Maryland Motion count is a stop.
* **Arkansas note:** Part B needed #698 in an image; v230 has it (YES above). Part A is running under Ramon's own words on v229; **do not change it.** But any Part A task started now uses `ddp-scrapers:227` / `-db:154` (the live revision), not 226/153, and the text steps run with whichever core their hand-run copy has. Arkansas has no dedicated reader, so the new block-break rule does not touch it; see section 5 for the stale-documents rule. Arkansas's own scheduled run for session 2027R is unaffected by #698 (it only acts when no LegislativeMeasures row matches a past session).

## 5. One more difference to read when a stale-documents dry run is printed

Core #353 (`0e3bcf3f`) makes the stale-documents removal also remove a stale row whose text equals a current document's text at the same bill and address. If Arkansas Part A or D.C. Part 3 runs on a core with #353 (v230's, `92b0695e`), the dry-run count can be higher than on `d4e7c1ea` for the same data. Print which core the hand-run used next to each count, and compare like with like.

## 6. What I did not do

No run, no change on production, no change to any package's steps, gates or stop rules. Each package's own list of what needs Ramon's own words stands as written.

Voatz off. No emails.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
