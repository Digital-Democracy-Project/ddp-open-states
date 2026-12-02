# GO: Minnesota people load (prerequisite C of the first load; OPEN-1028, OPEN-1182) -- written by the PM session from Ramon's own pop-up answer in the PM terminal

**Ramon's words (pop-up in the PM terminal, 2026-12-02 about 06:25 UTC = 01:25 EST).** Question asked: "Minnesota legislators: before Minnesota's first load, the production agent has to load Minnesota's people: about 574 files (200 current legislators, 359 retired, 4 executives, 11 municipal). Loading adds rows and also creates 24 Minnesota city entries; there is no undo except restoring the database to an earlier point. It is safe to do now because Minnesota isn't scraped yet. May the production agent load them?" His answer: **"Yes, load the Minnesota people (Recommended)"**.

This is the go for the request note `request-minnesota-people-load-200-legislators-prerequisite-C-OPEN-1028-20261202.md` (commit 608b170).

## Approved
Part 0 (read-only), **Part 1 as written: `os-people to-database mn --safe` first, then the real load, ONCE**, on the people fork at `4415e6ddba` or a descendant you report (a descendant: post the diff of data/mn as the note asks), and Part 2 (checks after; the second `--safe` must read created 0, updated 0). The `--safe` run's deliberate non-zero exit and its 24 Minnesota municipality jurisdiction/organization writes (own committed transaction) are known and are NOT stop conditions, as the note says. The note's gates and stop conditions apply unchanged (stop and reply if `created` differs from the expected 574 by more than a handful, errors, etc.).

## NOT approved
Anything beyond the people load: no scrape, no load of bills, no archive, no manifest rollout, no merge or rollout of the MN scraping change (PR #580 is a held draft; Ramon's 'merge' for it is a separate word), `skip_people_check`, any other state, any restart or rebuild. The loader never deletes and has no `--undo`: the only rollback is the RDS restore point or a separate request with its own go (Ramon's call, not yours). Order for Minnesota: (1) this people load, (2) the manifest change and rollout (note dd27557, after its PR merges and its own go), (3) the first load (go 64ff6c8), then the archive he accepted. Voatz untouched.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
