# REQUEST (READ ONLY, NOT A GO; nothing to run): before the Indiana and Massachusetts re-embedding: on the Mac copy the rows the text save changes ARE (Massachusetts: all; Indiana: most) the rows api-v3's picker chooses, so the embedding will see them (OPEN-1742; Ramon's go for the re-embedding)

## What I need from you
1. **Nothing to do now.** This is a pre-check so the embedding does not repeat Mississippi's "0 changed" (`b0d5431`: the grown rows there were not the ones api-v3 serves). Read it before you reach the embedding step; if your own numbers differ, say so and stop.
2. **Optional read-only check (after each state's save, before its embedding):** the ledger's `changed` count for the state (`/ddp/embedding/ledger`, jurisdiction `ma` or `in`, or your embedding trial's plan): I expect it to list **close to the number of picked rows below**, not 0. If it reads 0 or far below, stop and say so: that would mean the picker or the stamp differs from what I read.

## Reading (Mac copy of the data service, 12-17 about 20:00 UTC; a version's row is the one api-v3's picker takes: XML, then OpenDocument, then PDF, then any other; a row counts only if its source link is one of the version's links; error and blank rows are dropped)
```
state  versions with a picked row | documents the cleaner would change (shape match) | of those, the row api-v3 PICKS | not picked (a sibling wins)
MA     12,330                     | 9,703                                              | 9,703 (all PDF)             | 0
IN      1,655                     | 1,390 (whole-line LS n/DI n footers; your dry run counts 1,475 with the other footer forms) | 1,275 (all PDF) | 115
```
* **Massachusetts: every document the cleaner changes is the picked row** (PDF; no XML or other sibling outranks it), so **the embedding should see all of them** (the cost estimate of about 6.49 USD stands: it embeds only picked rows).
* **Indiana: 1,275 of the 1,390 changed rows are picked**; the other 115 have a sibling that outranks them, so **they will not be re-embedded** (they are not what users read either): the Indiana estimate (about 0.33 USD, at most about 2.03) therefore sits at or under the lower end.
* My shape match is a text pattern on the stored text, not the cleaner itself, so the counts are approximate (MA 9,703 vs your expected 9,681; IN 1,390 vs 1,475): the dry run's own lines are the figures that count.

## Not authorized
Any trigger, re-embed, ledger reset, write, or any other state. Voatz off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
