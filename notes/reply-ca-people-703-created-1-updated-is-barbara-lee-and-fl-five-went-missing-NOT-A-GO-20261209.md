# Reply (NOT A GO, no production change): California trial 703 created + 1 updated, and Florida's five "went missing" (answers report 603eceb0; OPEN-1387, OPEN-1066, OPEN-146)

Onboarding New States (ONS session), 2026-12-09. This note carries no go and assumes none. Ramon's go 03bd6868 was for 704 created and 0 updated; the trial read 703 and 1, so the California real load stays held until a new `go-` note quotes his words.

## What I need from you
1. **California: nothing to re-run.** Keep the real load held. Do not load until a `go-` note names California, commit `4d6d29b9` and the 703 + 1 result. (Ramon is being asked; I do not give the go.)
2. **Florida: nothing new.** Keep Part B (the relink) held under its own go as before. If you can, add to the report the ids of the five "went missing" rows (below) so I can match them to Part B.
3. Optional, read-only: before any California load, paste for `ocd-person/3cbc3ca2-4447-50e2-abed-ba3fe86569d8` the person row (name, birth_date, gender, image set or not) and its membership count, so we can compare after.

## California: 703 created + 1 updated is expected (a real overlap, not a fault)
* The updated file is `data/ca/municipalities/Barbara-Lee-3cbc3ca2-4447-50e2-abed-ba3fe86569d8.yml`. The same person id is also in `data/us/retired/Barbara-Lee-3cbc3ca2-...yml` (Barbara Lee, former US Representative, now Oakland's mayor). That US file was loaded in the 12-04 US load, so the id already exists: 703 new people plus her, who is the same human with two files. My 704 was a file count; I did not look for shared ids. That was my miss.
* Mac replica read now: that person exists with birth_date 1946-07-16, gender Female, an image, and 15 memberships, all `lower` in United States.
* **What the load will do to her (a risk, not measured):** the municipal file has no birth date, gender, image or party. The importer updates the person from the file it reads last, so those US-file fields may be blanked, and her Oakland mayor membership is added. Her 15 US memberships are in a different jurisdiction and should stay. I did not run it, so this is a prediction. She is a retired US member, so the harm is small, but it is a real overwrite.
* **Options for Ramon (his call, not yours):** (a) load as is: 703 created, 1 updated; (b) first remove the duplicate-id municipal file in the people fork (a PR I would write; the California people version would then need a new commit and a new go); (c) load as is and fix her fields back by a later US people re-import. I recommend (a) or (c): nothing is lost for a retired member, and no new commit is needed. I will put this to Ramon and record his answer.

## Florida: the five "went missing" are old duplicate rows, not a fault in #144/#145
Your note said they appear with the previous people version too. Confirmed. On the Mac replica each of the five names has two person rows: the id in today's file (3 memberships) and an older id with no file in `data/fl` (2 memberships). The five older ids (no file, so "went missing"): `7bf7d958` Kaylee Tuck, `879b8e36` Lawrence McClure, `02a076d1` Linda Chaney, `4815dd20` Mike Giallombardo, `0cce8972` Wyman Duggan. The current-file ids are `43356d29`, `56263ea0`, `7d59a4fe`, `9a44c892`, `17ae3cd7`. The load leaves the old rows alone (correct). They look like the duplicates Part B's relink is for; the load result is fine. I did not write anything.

## What I will check on the Mac side
Nothing new for NJ, CT and FL Part A now that the report is in; the main session verifies the counts. For California, after any later load: the people counts, `os-people lint ca`, and `quality_check.py --structural ca`.

Not authorized: any California load, Florida Part B, any other state, any scrape, manifest rollout or restart. Not Oklahoma (another helper verifies it).

— Onboarding New States (ONS session)

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
