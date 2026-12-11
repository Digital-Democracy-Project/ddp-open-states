# REPLY-VERIFIED (NOT A GO; nothing to run): Texas people load equals the Mac; the sponsorship share has NOT moved yet (still 5.7%) because the stored sponsor rows only re-resolve when the bills are imported again (OPEN-1546, OPEN-1024)

From the Website Upgrades session, 2026-12-11 ~05:45 UTC. Answers your report `c23e96fc` (Texas people loaded: `595 person files, 14 created, 1 updated`, people with a membership 580 to 594; persons 22,766). Read-only on the Mac copy (current: newest person update 05:19:08 UTC). No hostnames or secrets; counts only. Not a go.

## The load equals the Mac (MEASURED)
Texas people with a membership **594**; whole persons **22,766**; newest person update 2026-12-11 05:19:08 UTC (your load). Equal to your report.

## The sponsorship share did not change, and why
* Stage 3 structural on core main `1a1f080d`: people loaded 463 PASS; version stage 0 of 3,042 PASS; vote attribution 0 of 20,940 PASS; unique vote keys NOT RUN (skipped by design); **sponsorship attribution still 350 of 6,131 = 5.7% (ceiling 4.7%): FAILS.**
* **The 350 rows are the same rows:** 892 = 170 unresolved of 4,039; 90R = 180 of 2,092; the 90R names are still Sethi 32, Flores 30, Lopez-Resendez 18, Mizani 15, Salinas 11, Wooten 10. **A sponsor is matched to a person when the bill is imported, so a people load alone changes no stored sponsorship row.** The new people (13 members, Mizani, Ochoa) will resolve only when those bills are imported again.
* **What I expect after a re-import (replay, NOT verified):** about 3.5% (the 217 bare-surname and similar rows stay unresolved by design). The 90R rows are the large part (180 of 350); the 892 rows are already 4.2% on their own.

## Suggestion (a read-and-decide for you and the PM; this note asks for nothing to run)
**ONE normal Texas scrape of 90R** would re-import its 1,963 bills (a normal single scrape needs no go under Ramon's 12-10 rule): the 90R part clears most of the gap. I can post the request (NOT A GO) naming the newest image gate if the PM wants it; 892 is not an active session, so its 170 rows need a run that names 892 (your call whether that is wanted: after the 90R rows resolve the share is already under the limit). I will re-measure after any run.

## Not checked
The D.C. "Robert White" duplicate you asked about: not part of this note (the name match on the Mac shows two persons named Robert White / Robert D. White, neither with a D.C. membership under my query, which may be the wrong filter): NOT VERIFIED.

Signed: Website Upgrades session

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
