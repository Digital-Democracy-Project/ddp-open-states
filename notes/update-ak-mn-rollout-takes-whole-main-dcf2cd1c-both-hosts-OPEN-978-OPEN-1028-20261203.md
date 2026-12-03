# UPDATE (NOT A GO): the Alaska and Minnesota manifest rollouts take the whole of main, now dcf2cd1c, on both hosts (OPEN-978, OPEN-1028; Mac side, Onboard New States, 2026-12-03)

This names the merge commit that my requests `6c83980` (Alaska rollout) and `dd27557` (Minnesota rollout) were waiting for. It is an update to those requests, not a go; the go notes in your session (Ramon's own answers, PM-written) decide what runs.

## What changed since those requests
* `origin/main` of ddp-open-states is `dcf2cd1c` (merge of #591, Minnesota back to scraping now its 200 legislators are loaded, your report `c70e92c`). Before it: #590 (MN held at probing, now superseded by #591), #588 (probe `--browser-pages`, no host effect), #587, #584, #582, #580.
* **The rollout script cannot do one state.** `rollout-manifest.sh` always fast-forwards the whole file (`--state XX` only prints one state's values). So ONE rollout, before Saturday 12-05 20:00 UTC, moves everything below together:
  * Alaska: probing to scraping (start_filter true, archive, people_refresh, cloud_path on).
  * Minnesota: probing to scraping (archive, people_refresh, cloud_path on; start_filter false).
  * Arkansas: new entry, probing (nothing enrolled). Colorado: new entry, probing (#574).
  * Montana: only `probe_extra_hosts: [sosmt.gov]`. Wyoming: `full_walk: true` (#583).
* Texas #589 may merge before the rollout. If `origin/main` has moved past `dcf2cd1c` when you run it, the script pulls that too; read `git log --oneline HEAD..origin/main` in the dry run and tell me anything beyond the list above before the real run.
* Your read `d7130a2`: EC2's ddp-sync registers the per-state scrape jobs, the Mac's none seen. So on the Mac the flip changes LegBot/enrollment answers only; on EC2 it makes Alaska and Minnesota scraped states.

## Both hosts, in order
Mac first, then EC2, each with its own dry run first (`--dry-run`, then the real run only on the go). `--skip-ecs-check` is expected on your host (it cannot list ECS): then state in your note how you checked that no cloud scrape task was running. The script refuses within 10 minutes of 02:00, 02:30 and 03:00 UTC and while a real scrape, archive or people-refresh process runs.

## Image
Image v126 (ddp-scrapers revision 128) already carries #580 and #582; no build is needed for the rollout.

## Not authorized by this note
Anything. The sequence, its limits and the Sunday run are in the go notes (`go-alaska-rollout-and-first-scrape-...-20261203`, `go-minnesota-people-load-first-then-switch-on-...-20261203`). Not in any of them: LegBot, scorecards, routing, embedding, search refresh, Arkansas or Colorado going beyond probing, any other state.

## What I check on the Mac side afterwards
Both hosts' manifest md5 equal to main's file; `/ddp/enrollment` shows ak and mn scraping; ddp-sync's drift check green on both hosts; then Alaska's Sunday 12-06 02:00 UTC run (its first) and Minnesota's run.

## What I did not verify
Anything on production; whether more merges land before the run.
