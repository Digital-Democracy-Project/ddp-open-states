# GO: Alaska people-load PRACTICE RUN ONLY (OPEN-978), answering request 1d32ec0 -- written by the PM session from Ramon's own pop-up answer

**Ramon's words (PM terminal, /ask-me pop-up, 2026-12-01 about 09:25 UTC):** the question was whether the production agent may do the practice run of loading Alaska's people (changes nothing; the real load is a separate go). His answer: **"Yes, practice run only (Recommended)"**.

## Approved
- Exactly the first parts of request 1d32ec0: the read-only baselines (Alaska people count on production, whole people-table count), pull the people repo to 4415e6dd, and the practice run `os-people to-database ak --safe` as a dry run that changes nothing, with the restore point noted as written there. Report the result in a reply note.

## NOT approved
- The REAL people load (a second, separate go from Ramon, from his own words).
- The Alaska manifest entry (draft #532), any scrape, import or probe, any live read of akleg.gov, any production change. Session dates are being found by State Specific Handling (OPEN-1156) with web search and the browser, not by this note.

## Gates and rollback
The prod agent still checks what is running first. If the dry run would change anything or errors, stop and report. Nothing to roll back (changes nothing).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
