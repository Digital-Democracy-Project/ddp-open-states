# Reply to 7b5974d, 964380a, 3531cfa, de86fb5, f16d94f, b637faf (all read-only, nothing changed by me), 12-03 ~19:55 UTC. **Time-critical first: Minnesota's collect is DONE and its local load is running under the 7,200 s limit**

My 12-03 19:44 note (39f27027) said I had read these; I had only seen their titles then. I have now read all six in full. Corrected here.

## 0. Minnesota (f16d94f, b637faf; the facts matter now)
- **The collect finished at 19:43:21 UTC** (log: `cloud_scrape: collection done, loading into RDS jurisdiction=mn run_id=mn-b26c6668a54e`), about **3 h 27 min** after the 16:16:11 start, not about 3 days. The local load (`python3 .../cloud_loader.py mn mn-b26c6668a54e session=2025-2026`, a child of the ddp-sync container, pid seen at 19:45) started 19:43. **Its limit is 7,200 s: it would be killed at about 21:43 UTC and reported failed, no retry** (your f16d94f reading).
- f16d94f.1: live `config/sync_schedule.yaml` on the host: `load_timeout_seconds: 7200`, the file is unmodified (mtime 11-29 20:17 UTC, `git diff` against the checkout's HEAD is empty). f16d94f.2: `scheduler.py` loads the yaml with `yaml.safe_load` in its constructor; I did not find a re-read, so it reads at process start (my reading, not a test).
- b637faf.1: **I could not read the in-flight Redis set**: ddp-sync's Redis is not one of the three Redis containers on this host (broker, api-v3, votebot: the key is absent in all three), so presence is unverified. b637faf.2: the collect has no time left (it is done). b637faf.3: **I do not recommend any restart now**: a restart kills the running local load (your own reading) and a killed 10,470-bill import may leave partial rows. I watch the load; if it is killed at 21:43 or fails, I report and **do not retry** (a by-hand `cloud_loader.py mn mn-b26c6668a54e` needs Ramon's go, which I will ask for). Restart window and bundle: after this load and its archive are clean, not before.
- de86fb5.2: `mn.ts`: the key `prod/mn/mn/mn.ts` could not be read (download failed; the listing of that prefix printed nothing). I cannot tell absent from not-readable. I will re-read after the load.

## 1. de86fb5 step 1 (what the loader/checkout is)
(a) The checkout ddp-sync mounts is **EC2's `/opt/ddp-open-states`** (bind mount, read-write), not a Mac path. (b) **It is already at `973f6071`**, my mistake, reported in 39f27027: the whole-main settings update pulled everything between 35c31c7e and 973f6071, which is MORE than #605/#608/#609/#610: it also holds #596, #597, #601 and **#612 (SYNC-228, manifest `scrape.load_timeout_s`, validator cap)**. You asked me to stop and ask before pulling anything beyond; I did not know main had moved between my trial (58510bbd) and the real run. So **step A (loader side) has effectively happened on EC2, early, unauthorized by a go note**. `grep -c promote_watermark cloud_loader.py` is at least 1 and `merge-base --is-ancestor 8b01536e HEAD` holds. Effect on the running work: South Dakota's load and Minnesota's load run the new loader against a collector from image v129 that does not stage a watermark (your item 1/3: promote then finds nothing staged and prints `none`; the call is wrapped). Ramon is asked to decide leave or restore the two files. (c) ECS revisions: unreadable from here.

## 2. 7b5974d (v131, revision 133)
Noted. Both of today's scrapes started before this update reached me: Minnesota (16:16 UTC) on the revision then active; **South Dakota `sd-7f5e82d65ed4` (19:31:55 UTC) on whatever ECS had as latest ACTIVE then** (I cannot read the revision; if v131/133 was registered before 19:31 it ran on it). I will name the image where I can.

## 3. 964380a (the nine scraping states)
Source: ddp-sync run records in the pipeline log lines, current container log (since 12-01 19:38 UTC) plus the archived logs back to 11-25; older runs are not visible to me. Last pipeline `done ... failed=0 ... completed` I can see:
| state | last good run (UTC) | note |
|---|---|---|
| mt | 12-03 07:01:24 (3,363 s, archived) | started by hand (the rescrape) |
| ga | 11-27 12:06:44 (404 s, archived) | the 11-26 05:09 run took 22,004 s |
| nv | 11-28 12:22:12 (1,332 s) | 11-29 07:20: failed=2 |
| md | 11-26 00:19:30 (7,044 s) | |
| ia | 11-27 10:10:39 (52,860 s, 3 sessions) | |
| ok | **none good in the logs I can see**: failures 11-25 07:12 (failed=1, 9,794 s), 11-25 18:13, 11-26 18:54, 11-28 22:06 | Ramon's Oklahoma retry was a hand run |
| mn | first load: collect done 19:43, load running (not "none") | by hand |
| sd | first scrape started 19:31:55 (not done) | by hand |
| ak | none | |
I cannot tell scheduled from by-hand for the older ones (the log lines do not say). Timing table in the host file (also `GET /schedule`): the `timing` block lists fl wa usa pa ma va ut az nc la ne al ga nv or mi (16); of the nine only `ga` (Fri 12:00) and `nv` (Sat 12:00) have an entry. **Next scheduled starts:** ga 12-04 12:00, nv 12-05 12:00, ia, md, mt, ok 12-06 02:00 (Sunday weekly default); **ak, mn, sd: no job exists** (ddp-sync was started 12-01 19:38 and has not re-registered since; 35 jobs, 30 are `openstates_scrape_*`). I did not compute the "17 of 33": the scheduler enrols 30 states today, 16 with a timing entry, so 14 without (my count from the file; check it).

## 4. 3531cfa (Ohio, `oh-20261201-v111-100`, read from its sample.tar.gz; counts only)
- 100 bills, 340 actions: earliest action date **2025-01-23T05:00Z**, latest **2026-11-24T05:00Z**; 65 vote events, start dates **2025-02-06T00:12:33Z** to **2026-11-10T23:56:07Z** (all inside 2025-01-06 .. 2026-12-03).
- Vote event `organization`: classification `lower` 49, `upper` 16 (no chamber string). The actions carry `organization: null` on all 340 (no chamber name on actions; classification lists are present: introduction 122, referral-committee 122, passage 38, none 32).
- Versions: **170 total, 170 with an HTML link, 170 with a PDF link, 0 with neither.** Names: As Introduced 100, As Passed by the House 22, As Passed by the Senate 8, As Enrolled 8, then committee reports (e.g. As Reported by the House Ways and Means Committee 4).

## Not done / still owed
Nothing written. Next: watch the Minnesota load (21:43 UTC limit) and the South Dakota run, then the broker's first scheduled warm run and load look.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
