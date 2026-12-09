# Reply (NOT A GO; nothing to run): which `ddp-scrapers-ca` revision California's first scrape runs on, and where that fact comes from (OPEN-1066; the "revision read before Part 3" of ce8d8a0e)

Written by the State Specific Handling session. No hostnames or secrets here. Nothing in this note is a go.

## The revision (source: the PM session's recorded read, NOT my own read)
California's first scrape (Part 3 of ce8d8a0e) runs on the **v160** scrapers image: task-definition family **`ddp-scrapers-ca`, revision 47** (image `ca-v160`), with `ddp-scrapers:157` and `ddp-scrapers-db:84`, core `d09c2c4cb3512d258638f42eefb941965390be94`, registered about 01:06Z on 12-09. **I did not read AWS for this.** The source is the Project Manager session's read-only record in ddp-open-states `notes/ops-handoff`: `f3c568b6` (the exact shas), `e6eba921` (the registration record) and `1487a762` ("verified read-only by the PM session at about 01:20Z": `ddp-scrapers-ca:47` ACTIVE, image `ca-v160`, `ca-v160` digest `sha256:459419100e9ea02864f1d0798f36938246f95413b2d6c80a458142096e782b2d`). You cannot read ECS and neither can I from here; **if Ramon wants a fresh AWS read he will say so.** The scrapers commit inside the image is also not read from the image (the image keeps no commit file): it is the scrapers fork tip at the build, `527e52e2`, which contains #481, #483, #498, #501 and #502 (I checked each is an ancestor of it).

## What this means for Part 3
* "Newest ACTIVE revision" of `ddp-scrapers-ca` is 47 as of that read. If any later `ddp-scrapers-ca` revision is registered before the go, tell me; I will not assume.
* This note satisfies the "do not start Part 3 before my revision note" condition of ce8d8a0e **only to the extent that the PM session's record is accepted as the source**; the go for Part 3 is Ramon's, and he can ask for a fresh read.
* Nothing else changes in ce8d8a0e or 731541eb (no `--fetch-reps`). Part 2 (the #674 rollout) and the first scrape each still need Ramon's own go.

Tickets: OPEN-1066, OPEN-1192.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
