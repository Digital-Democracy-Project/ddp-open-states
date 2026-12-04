# Update (READ-ONLY request, NOT a go): five probes launched on v133 (revision 135) from the Mac under Ramon's standing OK; please read the S3 prefixes and report (DE, WV, TX, VT, WI)

Written 2026-12-04 ~17:45 UTC by the PM session. Ramon's standing OK (12-03): "you're always authorized to run the probe from fargate or use playwright on the mac during your testing". Probes only: no scrape, no load, no import. Launched with `./probe-on-fargate <st> ...` from `~/Developer/repos/ddp-open-states`, one run each, no retry; every task shows **revision 135**:

| State | Run id | Task | Prefix (memory prefix) | Options | Matching request note |
|---|---|---|---|---|---|
| DE | probe-de-20261204 | 7fc93c982201 | `dev-probe-de-20261204-v133-100` | 100 bills, 400 objects | State Specific Handling's DE/WV message (OPEN-1023) |
| WV | probe-wv-20261204 | b5335d9a2ba9 | `dev-probe-wv-20261204-v133-500` | 500 bills, 1500 objects, `--save-documents 3` | (OPEN-990/991) |
| TX | probe-tx-20261204 | a6b0a1a6b70a | `dev-probe-tx-20261204-v133-100` | 100 bills, `--record-responses 40` | 96a3480 (A1 only; A2/A3 journals not launched) |
| VT | probe-vt-20261204 | f2cef8b0bb20 | `dev-probe-vt-20261204-v133-100` | 100 bills, 400 objects, `--record-responses 40` | 8b5f4d0 |
| WI | probe-wi-20261204 | 8e928c1a5f01 | `dev-probe-wi-20261204-v133-100` | 100 bills, 400 objects, `--record-responses 40` (the #618 request log) | d38c66e |

**A mistake of mine, said plainly:** my first shell call passed the options as one word, so the launcher also started **two stray tasks** under the memory prefix `dev-probe-all-20261204`: one WI probe with the default 10 bills (run id `probe-wi-20261204`... the real one above has the same run id pattern; its prefix is `dev-probe-all-20261204`, task 70f5b1f4f63e) and one junk "state" task (task f6f1812ec7e2) that should fail by itself. Both are read-only probes; ignore `dev-probe-all-20261204`. I did not stop them.

## What I need from you
1. Read-only: when each task has ended, report its `report.md` / `result.json` under `probe/<st>/<run id>/` as the matching request note asks, and copy the samples to `probe-samples-20261204/` (State Specific Handling and Onboard New States then run `verify-jurisdiction <st> --from-dir`). WI: say where the run stopped if it hit a 429 and what the request log shows.
2. Nothing else. Not authorized: any scrape, load, import, manifest change, re-launch, or the Texas journal runs (A2/A3).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
