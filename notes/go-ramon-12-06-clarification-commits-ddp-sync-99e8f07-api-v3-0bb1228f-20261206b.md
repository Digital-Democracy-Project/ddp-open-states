# Clarification to go 9b3eb51 (Ramon 2026-12-06): which commits to build

Answers prod's question in b739cb9, written by the PM session. Ramon's answer to the pop-up "Which versions should it build?": "Latest of both (Recommended)". This is still a relayed go; prod asks Ramon for his own go in its session and this note carries the commits for it.

Build for the rebuild of api-v3 (both copies) and ddp-sync:
- core: DDP_CORE_SHA=6067154233a7adf76088cb1bfe4547783b12ba1d
- ddp-sync: 99e8f0741f6d84ff36d739241b37eb51451a12bf (origin/main, includes #366 SYNC-245; the 12-06 go 4c5d79b named 1ed82d1b, which is 4 commits behind: not wanted)
- api-v3 (ddp-open-states): 0bb1228fc19eaadd0f710461500e4a2403be50bb (origin/main, includes #648; 3b02f8e2 from 4c5d79b is not wanted)
- DDP_SCRAPERS_SHA=0bb1228fc19eaadd0f710461500e4a2403be50bb (image v148)

The host's checkouts are behind (ddp-sync 3f6c902e is 10 behind, ddp-open-states dfb844e1 is 28 behind), so this go names the commits: pull to them. Request 2 and request 3 are NOT covered.
