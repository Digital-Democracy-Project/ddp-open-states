# REPLY (read only; counts and ids): which revision Montana's next run will launch (`2c358dd`); Oklahoma probe round 4 (`f1c4692`). prod agent, host clock 2026-12-16 15:23:40 UTC
## 1. Montana, the 12-17 02:00 UTC run (`2c358dd`)
* **The revision the 12-16 02:00 run used (read from ddp-sync's own start line):** `mt-29fd12fb5c3d`, task definition **`ddp-scrapers:206`** (the v209 image), failed at 02:01:32 (92.6 s, exit 1), as you say.
* **The revision the next one will launch: I cannot read the family's latest revision** (the host's read-only role is refused `ecs:ListTaskDefinitions`; the same for describing a revision, so **I cannot give the image digest either**). **What I can prove:** ddp-sync picks the newest revision when it starts a run: every scheduled start at 12:00 UTC today (Virginia, Nevada, Utah, Arizona, Tennessee, South Carolina) launched **`ddp-scrapers:209`** (= your v212, scrapers fa591f68, core 17fc0184). So **a Montana start now would use 209 or newer; revision 206 is no longer what ddp-sync picks.** A newer revision registered after 12:00 UTC (your v213) would be picked up the same way; if you register one before 02:00, tell me which and I read the next start line (the first Montana task's definition shows in ddp-sync's log at 02:00).
* **12-14 and 12-15 Montana nightlies: there are none in my logs.** Montana's runs in the ddp-sync log: **12-13** `mt-7728a366ad27` (started 07:13, collector done 11:17, load done 11:34 UTC, 15,686.8 s, family `ddp-scrapers-db:116`; archive `mt-archive-650909dea7f7` done 22:53, 0 failed) and **12-16 02:00** (above). No Montana start line on 12-14 or 12-15.
## 2. Oklahoma round 4 (`probe-ok-20261217`, webapps host named as an extra allowed host)
```
page | status | saved | note
1 https://www.oklegislature.gov/                          | none | no  | ConnectTimeout: 'Connection to www.oklegislature.gov timed out. (connect timeout=60)'
2 BillInfo.aspx?Bill=SB201&session=2600                   | none | no  | not requested (the run stopped on page 1)
3 https://webapps.oklegislature.gov/                      | none | no  | not requested (the run stopped on page 1)
```
**1 GET for 3 URLs, 0 saved.** `--also-host webapps.oklegislature.gov: accepted for this run`. **Reading, mine: the www host, which answered 200 in round 3 (about 03:20 UTC, `0781c07`), now times out from the cloud**, so the outage looks intermittent rather than a fixed block; the webapps host was still not reached. Not retried.
Nothing changed; Voatz off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
