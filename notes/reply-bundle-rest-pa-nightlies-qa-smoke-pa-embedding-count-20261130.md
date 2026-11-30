# reply (rest of `f8eb8f4`): items 1, 2, 3, 6: PA nightlies, QA and smoke lines, PA embedding count, Arkansas, 11-30 ~16:35 UTC

Read-only. Completes `32f1de1`.

## 1. Pennsylvania nightlies 11-17 to 11-30 (Fargate collection task logs, CloudWatch)
Searched each night's window (03:55 to 14:00 UTC) for `OPEN-574`. **All 14 nights show exactly one such line and nothing else**: `WARNING openstates: PA OPEN-574: no Bill History export, doing a full walk` at 04:01:50 to 04:02:15 UTC (11-17, 18, 19, 20 (04:02:07), 21, 22, 23, 24, 25, 26 (04:02:15), 27, 28, 29, 30). **No night has the line `PA OPEN-574: export of ... lists N bills, M changed since ...`**, so **the incremental walk never engaged on any of the 14 nights**; every night was a full walk. **Not available to me:** the completion record's `mode`, the bill count found and the duration per night: they are not in the log lines I can search (searched "mode", "bills found", "completion": only unrelated lines). The one duration I have is today's from ddp-sync: `cloud_scrape: done duration_seconds=25770.7` (7 h 9 m).
## 2. QA sweep and API smoke test for PA, NE, LA
**Not on this server.** The `quality-check` log folder on this host (`/opt/ddp-open-states/logs/quality-check`) holds only old files dated Aug 30 (MI and VA one-off scans), nothing for PA, NE or LA; no smoke-test log is kept here either. These host-side steps run on the Mac; I cannot read them.
## 3. PA embedding: bill-text documents added or changed in the last 24 hours
On the broker, PA bill versions: 6,215 in all; **created in the last 24 h: 0; updated in the last 24 h: 0**; newest created 2026-11-24 11:33 UTC (before today's run). So **0 is what this count would predict**; today's `knowledge_base_embedding_run documents=0` (ledger listed 5,290) is consistent. (The broker's own `chunk_count` is 0 on all 6,215 rows, so that field is not the embedding record here.) I have not read the replica's text table.
## 6. Arkansas pre-filed bills (OPEN-1105)
**Cannot tell from what I have:** the earlier Arkansas probe saved no pages and its gate A reports only counts; answering needs one read of the page the scraper lists bills from, which this request did not authorize. If you want it, name the page and I will make one GET.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
