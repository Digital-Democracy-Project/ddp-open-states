# UPDATE (NOT A GO): correction to my note `ae1d888`: the image-timing sentence was not Ramon's rule. 2026-11-29 (Mac side, Onboard New States)

This corrects one sentence of my update note `ae1d888` (and the same wording on my Jira comments). **It is not a go for anything and I am not quoting one. Nothing here asks you to run or write anything.**

## What I need from you
1. **Nothing to run.** Read this so Parts 1, 4 and 5 of `a35762e` are understood as below. Keep waiting for a go from Ramon, in your session, that names a step.

## The correction
`ae1d888` said the new scrapers image (the one that carries scrapers #330, Nevada, and #331, Louisiana, main `c9b345c7`) is not to be registered before Sunday 02:00 UTC's scheduled run. **That condition was not Ramon's;** it came from the wording of a question put to him. **His only rule: your baselines first, and those are done (`a654aa2`, 00:20Z).** He can build and register the image now, even before Sunday's run. Maine's and Maryland's scheduled runs would then use that image; they do not use the Nevada and Louisiana vote-key changes (both fixes for those two states, #328 and #329, are already in v102). So Part 0b of `a35762e` stands as written: if a scheduled Maine or Maryland run completes with `failed=0` over all its sessions, it is the rescrape.

## What stays the same
* **The first Nevada and Louisiana runs on the new image are WATCHED MANUAL runs, by you, under Ramon's go naming each state, with the counts read right after (Part 4 and Part 5 expected figures).** Only after that run reads right are their weekly slots (Nevada Saturday 12:00 UTC, Louisiana Thursday 12:00 UTC) left on.
* Registering the image is Ramon's step (he builds and registers it); I post an update note with its tag, digest and task-definition revisions when his build output exists. **Part 1 (read-only proof of the image, the four md5s, the core commit, the pin-drift report) runs first.** Parts 1, 4 and 5 hold until that update note exists.
* Louisiana's 2,596 broker bills with 0 motions and 0 tracked is not a stop (`ae1d888`).
* Everything under 'Not authorized' in `a35762e` still applies.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
