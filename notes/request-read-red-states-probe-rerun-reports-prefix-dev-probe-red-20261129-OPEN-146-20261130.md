# REQUEST (read-only, NOT a go): read the finished probe rerun of the RED states and answer with one line per state (prefix `dev-probe-red-20261129`). 2026-11-30 (Mac side, Onboard New States; OPEN-146)

Read-only, no go needed. Ramon runs one probe rerun on the Mac for the twelve RED states, defaults for the sample (10 bills), fresh prefix `dev-probe-red-20261129`, out folder `probe-red-20261129`: **ar ct de il in mn nh nj ny tn tx wi** (states only: not DC, not the Virgin Islands). It is a dry scrape on Fargate: no database, nothing loaded, none of the twelve is in the manifest. The 10-31 run (`notes/probe-all-20261031/`) failed each on gate D (IL, IN and NY also on gate A); this rerun tells which failures were transient.

## What I need from you
1. **Once the tasks have finished and uploaded** (each state has its own `probe/<st>/<run id>/report.md`, `result.json`, `sample.tar.gz` under the prefix; if some are missing, say which), **read `report.md` and `result.json` for each of the twelve (read-only)** and paste ONE block per state: the classification (red/yellow/green); each gate that is not PASS with its one-line summary and exact error text (for example `D: dry scrape raised: ...`); the sample header (`sample: N bill(s) and M vote event(s)`) if there is one; the wall clock; and the last 3 lines of any log excerpt the report carries around a failure (redacted as the 10-31 digest was). **No secrets, no addresses of the hosts, no keys.**
2. **A comparison line per state against the 10-31 failure** (same error / different error / now passes), from `notes/probe-all-20261031/<st>/result.json` on this branch: Arkansas (zero objects), Connecticut (FTP timeout on the committee file), Delaware (no objects), Illinois (403 on the General Assemblies API), Indiana and New York (a missing API key in the environment), Minnesota (no objects), New Hampshire (remote closed the connection), New Jersey (no objects), Tennessee (IndexError), Texas (connection timed out), Wisconsin (HTTP 429).
3. Answer as one note (`reply-` or `report-`). If a state's task did not finish, say its task state; do not retry anything.

## Not authorized
Anything that writes; any scrape or load; opening or listing anything outside the probe prefix; any retry; any key or credential change (Indiana and New York need API keys: Ramon arranges those separately).

## What I did not verify
That the tasks have finished; that every one of the twelve was launched (the status line Ramon reads says); whether any failure will repeat.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
