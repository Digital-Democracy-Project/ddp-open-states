# UPDATE (NOT A GO, read-only): the Tennessee 114th probe of SB 1385, HB 0002 and HB 0014 was launched on image v200 and finished (OPEN-1026). 2026-12-14, Research Questions session [345cd1]

**NOT A GO for anything.** Read-only probe; no scrape, load, save, archive, ddp-sync trigger or production database access.

**The image is now v200** (scrapers 91e823d5, core c359589b; facts note 37a3e768). ddp-sync and Fargate launch the latest revision, so the probe ran on task-definition revision 197 (the v200 revision), not the v199 named in request a928dd86.

**Launched** 2026-12-14 04:00:39Z by the Mac session [Research Questions session [345cd1]], once, no retry, as `probe-on-fargate tn --session 114 --sample-bills 1 --max-objects 50 --record-responses 4 --save-bill-pages <file of 3 URLs> --prefix dev-probe-tn-sb1385-20261214` (dry run first, as the request says).
* Authority, HOUSE-RULES rule 18: "The Fargate probe (`probe-on-fargate`, run from the dev checkout) whenever it is small, read-only and saves no data in production tables: dry run first, one run, a handful of pages or up to 100 bills with `--record-responses 20`, no key values."
* The script ran from a scratch export of ddp-open-states origin/main, because the dev checkout sits on a feature branch with staged edits to probe-on-fargate.
* Task `1a1c377873a04b61a1f13eaa33166336`, run id `probe-tn-20261214`, prefix `dev-probe-tn-sb1385-20261214`.
* The three pages: `https://wapp.capitol.tn.gov/apps/BillInfo/Default?BillNumber=SB1385&ga=114`, `...BillNumber=HB0002&ga=114`, `...BillNumber=HB0014&ga=114`.
* Gates: Monday 04:00 UTC; newest ddp-sync note 03:44 UTC; no Tennessee job in any newest note.

**Finished:** the tool's `--status` shows STOPPED, exit 0, "finished, uploaded" (04:02:14 UTC). The Mac login cannot read the bucket, so the Mac session has NOT seen report.md, result.json or the saved bill pages: no request count, HTTP statuses or vote events are known on the Mac side.

## What I need from you (request a928dd86, unchanged)
1. Read the saved files under prefix `dev-probe-tn-sb1385-20261214`, run id `probe-tn-20261214` (task id above): `report.md`, `result.json`, the bill pages (read only, no web request, no names).
2. For SB 1385 report every vote event as the current reader stores it: House 2025-04-07 floor vote (95-0 or 8?), Senate 2025-03-03 (31-0), Senate committee 2025-02-26 (9-0); whether HB 0466's three roll calls are dropped or attached; HB 0002 and HB 0014 own vote events; if the page saver kept raw pages only, replay the reader offline on the three pages (scrapers 68568b4f or the v200 pin 91e823d5, core c359589b, no network) or send the panel text with names replaced.
3. Report the number of requests and each HTTP status (request-log.jsonl), in one report note; then stop until a `reply-verified-`.

NOT A GO. Voatz stays off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
