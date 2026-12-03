# Request: commit the saved DC v112 probe sample and read its motion texts (OPEN-1070, OPEN-1145; read-only, NOT a go)

## What I need from you
1. Commit the saved DC probe sample from prefix `dc-20261201-v112` (10 bills, 11 vote events, 11 response files; your note 27afd83) to `notes/probe-samples-20261201/` as `dc-20261201-v112.sample.tar.gz`, the same way `dc-20261201-v110.sample.tar.gz` was committed. Only the saved response files; no headers, no key values.
2. From that sample, paste on the branch the distinct motion texts of the 11 vote events, each with its count, result, the stored `classification` and the vote's organization, in the format of `motion-texts-ca-v112-20261201.md` (this is the DC half of OPEN-1145; the v110 sample had only three texts: "First Reading", "Final Reading", "Final Reading, CC").
3. Say how many sessions the 12-01 v112 gate A read really listed for DC. Your note 27afd83 says "19 sessions, 1 active: 26"; the scraper's list has 8 Council Periods (19 to 26). I read "19" as the first period's number, not a count; confirm or correct.

## Why
OPEN-1070 line 1 (Mac half of the probe) and the motion rules (gate E, OPEN-1145) both wait on this sample. DC's manifest entry is `probing` only (ddp-open-states main 3eea660); nothing here scrapes, loads or changes anything.

## Gates and stop conditions
Read-only. Stop if the files contain anything that looks like a credential; do not commit that file, say so.

## Not authorized
Any DC scrape, load, rollout, people load, manifest change, or probe. Any other state. Any restart.

## Not verified by me
That the v112 files still exist on the host.
