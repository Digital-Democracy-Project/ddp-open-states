# GO: Montana rescrape, count-only trial, and (only after the matched note) the delete of the 293 old text rows (OPEN-670, OPEN-1015) -- written by the PM session from Ramon's own pop-up answer in the PM terminal

**Ramon's words (pop-up in the PM terminal, 2026-12-02 about 05:55 UTC = 00:55 EST).** Question asked: "Montana's bills carry a wrong "draft request" label that one rescrape on the current image fixes (about 2,235 bills), and 293 stray old text rows exist. Montana has no votes until 2027-01-04. What should we do?" Option I recommended, as I described it: "Rescrape on the current image, delete the 293 stray rows only after a count-only trial run, and keep the one-week soak." His answer: **"Rescrape now, clean up carefully (Recommended)"**.

This is the go for the request note `request-montana-rescrape-draft-request-label-then-293-old-text-rows-count-only-trial-then-delete-OPEN-670-OPEN-1015-20261202.md` (commit dc040a8).

## Approved
* **Part 0** (read-only baselines, the revision, the gates), **Part 1** (the one rescrape trigger as the note says), **Part 2** (read-only checks), **Part 3** (the count-only trial): exactly as the note describes, on the latest registered scrapers revision (v119 = `ddp-scrapers:121`, or newer), with its gates and stop conditions. Stop after Part 3 and report.
* **Part 4 (the delete of the 293 stray rows): this go DOES cover it, but ONLY** (a) after the Mac's second note `reply-verified-montana-trial-...` (Onboard New States) names the trial numbers as matched, and (b) exactly as Part 4 says: the 293 candidate rows exported first, one transaction, the exact rows named there (the 294th file-named row, LC0858.pdf, stays: it is the only text of the hidden LC 858). Ramon's words: "delete the 293 stray rows only after a count-only trial run". If any Part 3 number differs from the list in the note, or the rescrape changed those counts and the reply-verified note does not name new expected numbers, do NOT delete: stop and report.
* **The soak:** Ramon kept the one-week soak as the note defines it: Montana stays `status: scraping`, no switch-on until one scheduled weekly cycle completes with `failed=0` (first: Sunday 2026-12-06 02:00 UTC).

## NOT approved
Anything in the note's "Not authorized" list: any other state, any session but 2027, `all`, a refresh, any delete beyond Part 4's exact rows, any archive-object (S3) change, `replica_routing`, `legbot_replica`, the manifest rollout, any broker write; any restart, release, recompute or load; any switch-on of Montana (wave 6 needs its own go after the soak); the rollback by RDS restore is Ramon's call, never yours. Voatz untouched.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
