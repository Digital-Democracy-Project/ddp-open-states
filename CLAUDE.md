# CLAUDE.md

---

## STOP — READ THIS FIRST: work in the dev checkout, not this one

The operations checkout (the local clone that has no `-dev` suffix) is the one the people who run
this system use for operations and read-only checks. Production scrapes run in cloud tasks, not
from this clone, but tools and scripts are still run from it, so treat it as live. Do **not** edit
files or switch branches here, not even for documentation — work in the separate dev checkout
(the clone with the `-dev` suffix) instead, branch from there, and open a PR back to this repo's
`main`. Before touching anything here, check that no run is using it
(`ps aux | grep run-scrape`) — if one is running, leave this checkout's files and branches alone
until it finishes. Read-only operations (querying the DB, reading logs) and deliberately running a
script here (e.g. a one-off backfill) are both fine — neither is a code change.

**This warning is for human/interactive sessions on the local machine where both checkouts live.** An automated pipeline
(e.g. CodeBot) running inside its own disposable workspace clone of this repo is a different
case — see "Dev/prod checkout discipline" below.

---

Instructions for Claude Code sessions working in this repository.

## Dev/prod checkout discipline

This repo has two local checkouts, sharing the same GitHub remote:

- **The operations checkout** (the local clone without a `-dev` suffix). Production scrapes run in
  cloud tasks, not from this clone, but the operations scripts and tools are run from it, so it is
  treated as live: never edit files or switch branches here while anything is running from it
  (`ps aux | grep run-scrape` first).
- **The dev checkout** (the local clone with the `-dev` suffix): an isolated dev/test checkout (own
  venv, own Postgres DB, own `openstates-core`/`openstates-scrapers`/`people` checkouts). Do all code
  changes and testing here, never in the operations checkout.

**Work developed in the dev checkout must land via a pull request, not a direct push or local
merge — as a matter of discipline, added 2026-07-25.** Both checkouts point at the same remote, so
pushing straight to `main` (or fast-forward merging locally and pushing) is technically possible,
but don't do it: open a PR for the dev-to-main promotion every time, even for a small change, so it
gets one last review pass before it reaches the clone the operations tools run from. This applies to
both `ddp-open-states` itself and its nested `openstates-core` / `openstates-scrapers` checkouts.

**This dev/operations split is local-checkout-only — it doesn't apply to an automated pipeline's
own clone.** The two local checkouts are hand-maintained directories on one local machine that
happen to share a GitHub remote. A CodeBot (or similar) task clones that same remote fresh into its
own disposable workspace, which is a third thing entirely — already isolated by construction, safe
to edit directly, and unrelated to either local checkout. It should make its changes directly in
its own workspace clone, branch and PR from there as normal, and never look for or reference the
human's local dev checkout — it is a separate, human-owned local checkout on one machine that the
pipeline has no knowledge of and no business touching. (Found 2026-08-01, OPEN-17: an automated
CodeBot run read the STOP section above literally and pushed a real, correct fix into the human's
own dev checkout under the human's own git identity instead of its own workspace, orphaning the fix
from CodeBot's PR/reporting pipeline entirely.)
