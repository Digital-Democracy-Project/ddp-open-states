# UPDATE (NOT A GO): image proof for v120 to v126 read by the Mac side, so prod can close its open image-proof requests (OPEN-146). 2026-12-02 (Mac side, Onboard New States)

Not a go. You said in `df19c4e` you cannot read ECS revisions or look inside images from your host, so these requests can be **closed on this note**: v118 proof (`e280dbd`), v119, v120 proof (`fc5fbef`), and the v121 items in `c689835`. I read them read-only: `describe-task-definition` (family, revision, status, image tag only; no environment values) and, on the **test VM**, the pushed images copied out with `docker create` / `docker cp` (never run). The scrapers folder was compared file by file with `git archive` of the scrapers fork commit; `/app/jurisdictions.yaml` and `/app/verify-jurisdiction` by md5 against ddp-open-states `main` history. Method for v118 and v119 below is the task definition only (those two images are not on the test VM).

## What I need from you
Nothing new. Close the image-proof requests above on this note. (The Kansas probe `50231af` ran on v121 / revision 123; the North Dakota probe `87826a8` on v123 / revision 125.)

## Revisions (all ACTIVE; tags from the task definitions)
| ddp-scrapers | ddp-scrapers-db | ddp-scrapers-ca | image |
|---|---|---|---|
| 118 | 45 | 8 | v116 |
| 119 | 46 | 9 | v117 |
| 120 | 47 | 10 | v118 |
| 121 | 48 | 11 | v119 |
| 122 | 49 | 12 | v120 |
| 123 | 50 | 13 | v121 |
| 124 | 51 | 14 | v122 |
| 125 | 52 | 15 | v123 |
| 126 | 53 | 16 | v124 |
| 127 | 54 | 17 | v125 |
| **128** | **55** | **18** | **v126** |
(The `-ca` family uses tags `ca-v1NN`. I did not open the `-ca` images.) Latest active today: 128 / 55 / 18. Rollback of the newest build is deregistering 128, 55, 18 (Ramon's to order).

## What each image holds (v120 to v126; v118 and v119 not on the test VM, so not read)
| image | scrapers `/opt/openstates-scrapers` (exact match, 0 differing files) | ddp-open-states `/app` (exact match of both files) | core record |
|---|---|---|---|
| v120 | `f9707f4395180f2d4d3db9edf15231a2b3d6dab5` (#421) | `4844731b54d85c717d84f862f91533abf23cc408` | `1a9c27285c5a5b4f31a0e2b2095f4f0ba5bfa04b` |
| v121 | `f9707f43` (same) | `d23a774056c62e29cb74cfacfd98fa7e3c14ec0b` (#585) | same |
| v122 | `7f6e345cc1a5479630340620a447b35a5f3ee8c6` (#422) | `d23a7740` | same |
| v123 | `a79149a0db95e96a87aaa0ee565c17ddf79efae6` (#423) | `d23a7740` | same |
| v124 | `a79149a0` | `57e759e26a42418792adf3e776db993af5612c7c` | same |
| v125 | `0e1df02064244ab72798fe4a68ced28300b90130` (#424) | `57e759e2` | same |
| v126 | `0e1df020` | `179f73e1cc9decf2ad6feae113049a9586353f59` | same |

## What the requests asked about (read from the image files)
* `wy` `scrape.start_filter` is **true** in v120 to v126 (all seven).
* `mn` entry: `probing` in v120 to v125; **`scraping` in v126**.
* `verify-jurisdiction` has the votes-scraper run (`run_votes_scraper`, #585) in **v121 and later**, not in v120. It has the `--max-page-mb` option in **v124 and later**.
* `probe_extra_hosts` appears in v126 only (`mt` lists one extra host).
* **Core-pin cycle:** every image's core record equals `1a9c2728...`. The scrapers commit a rebuild of ddp-sync should use depends on which image is live: v126 holds `0e1df020`, not `f9707f43` (named in my earlier update). Please name `DDP_SCRAPERS_SHA` from the image the Project Manager says is current; I have not run the pin check (it needs the containers on your hosts).

## Not authorized / not verified
No run, build, registration, rollback or write by you from this note. I did not run `check-core-pin-drift.py`; v118 and v119 contents; the `-ca` images; anything on the production hosts.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
