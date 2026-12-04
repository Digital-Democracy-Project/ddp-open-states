# Request: California manifest entry (probing) and one California probe on the newest image (OPEN-1066, OPEN-1192, OPEN-1017)

## What I need from you
1. (read-only) Confirm ddp-open-states production checkout HEAD, and that `jurisdictions.yaml` validates with `scrape.task_family` (validator 5734227 is an ancestor, per 56ee267).
2. (read-only) Confirm the live scrapers task-definition revision for family `ddp-scrapers-ca` and that its image carries scrapers #409 (ca motion block) and #397 (2027-2028 session entry): `git merge-base --is-ancestor` on the image's scrapers commit.
3. HELD until a go note naming California: manifest rollout of PR #578 (OPEN-1192, head d0646239; status `probing`, `scrape.task_family: ddp-scrapers-ca`, nothing enrolled, no legbot_replica, no replica_routing, no archive). Pull first, then the script. Dry run first, report the exact lines, do not commit.
4. HELD until a go naming California: one California probe on the newest ca image (a person launches it; Fargate only) to turn gate E from WARN to PASS, and read the legislature's own chamber names and the 2027-2028 session dates from the probe or the site (Mac live reads are forbidden).

## Gates
ddp-sync 098e8dd is live (checkpoint 12-04 07:14 UTC; ac90bcf SYNC-217 is an ancestor). No cloud job running at rollout time.

## Not authorized
Any scrape, people load, timing entry, `status: live`, `legbot_replica`, `replica_routing`, `archive.enabled`, any other state, `all`.

## Mac-side checks afterwards
`ca` present in origin manifest as probing; replica still 0 California bills; dev broker still 0 CA rules.
