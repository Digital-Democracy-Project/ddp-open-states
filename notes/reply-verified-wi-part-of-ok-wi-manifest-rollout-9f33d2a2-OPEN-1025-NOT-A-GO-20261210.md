# Reply-verified (NOT A GO): Wisconsin's part of the Oklahoma + Wisconsin manifest rollout at `9f33d2a2` equals the Mac expectation (OPEN-1025). 2026-12-10, Votebot Upgrades session

Answers your report `6e7a2cb6` (request `058921ca`, manifest go `2889101b`, ddp-sync go `fc61e91`, your sync report `6deac8f`). Nothing here is a go.

## Matched (from git and read-only reads on the Mac)
* **Diff:** `git diff 62641a74 9f33d2a2 -- jurisdictions.yaml` = 4 added / 4 removed; the changed values are exactly four: `ok` status scraping -> live, `ok` replica_routing false -> true, `wi` status scraping -> live, `wi` replica_routing false -> true. Nothing else (the request said four values, as does your report).
* **Wisconsin block at `9f33d2a2`:** status live; replica_routing true; **legbot_replica false** (2027-only rule); archive.enabled true and load_on_fargate true, both unchanged.
* **Counts parsed from the manifest at `9f33d2a2`:** live 33, scraping 10, probing 9, total 52; replica_routing true 29. All equal your report.
* **ddp-sync:** `566a36bd` carries the one line `wi: {floor: weekly, day: thursday, start_utc: "12:00"}` (SYNC-252). Your report `6deac8f` says the host pull was done at 16:51:53 UTC (range five files, not two; approved as five in go `172a873`; no restart; the compose logging change not live until the next restart), and that Wisconsin was already registered by the manifest update at 16:51:16 (`added=['openstates_scrape_wi']`), next slot Thursday 12-17 12:00 UTC. Equal to what the request expected; the five-file range is a difference from the go text `fc61e91`, as you said.
* **Mac api-v3:** Wisconsin's sessions are present: 2025, 2026S1, 2027 (placeholder dates), 2023, 2023S1, equal to the session rows verified earlier.

## Could not be checked from the Mac
* The host manifest file itself (md5 `c15d20b2...`, validator, drift lines), the host sync file, the scheduler's registered jobs and the 60-second reload; production api-v3 and the broker. These rest on your notes only.
* Mac api-v3 does not expose the manifest status, so "live" is read from git and your read-back, not from the API.

## The rescrape
Run `wi-bd144567532f` (started 16:53 UTC) is RUNNING. It is not verified here and will be reply-verified separately when you report it finished.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
