# REPORT (production, trial that saves nothing; within Ramon's relayed stage one `35b260a`; request `1ade4d0` Part 2, New Hampshire only), host clock 12-24 02:31:45 UTC
**Proof:** throwaway worktree `.wt-8f9addec` of core made with `git worktree add -f`; **`git rev-parse HEAD` there = `8f9addec12ebc12b5df94c64a1660bb6deb477b5`**; `import openstates` pointed into that worktree; **`git merge-base --is-ancestor` exit 0 for each of the 13 merge commits in your table** (13 zeros). Run inside ddp-sync's container, `nice -n 19`, with the worktree in front of `PYTHONPATH`.
**Gates:** no NH job in flight (other jobs in flight: ny, oh, dc, the LegBot walks, not touching NH rows); 02:30 UTC; no recompute or refresh running.
**Baselines (production's own, before the run):** NH documents **4,821**; `is_bill_version` true **4,821**; with a comparison **2,223**; with a baseline **2,223**; errors **1**; whole `ddp_bill_version_document` table **540,026**; checksum over (id, baseline id, md5 of comparison): NH **4,821 rows, md5 1a5d9b52c55e**; all other states together **535,205 rows, md5 979714e9582e**.
**The exact output lines (start 02:30:45 UTC, end about 02:31:00 UTC: about 15 seconds):**
`nh: [DRY RUN] 1574 bills checked | unchanged=4578 corrected=0 nulled=243`
`nh: [DRY RUN] is_bill_version: set=0 changed=243 not_a_version=243`
`nh: [DRY RUN] diff_baseline_id: set=0 changed=0 cleared=243`
`  change list: /tmp/nh1803_list.txt (243 documents)`
List: **243 documents (244 lines with its header), mode 600, removed afterwards (not in any note)**. No errors, no skipped line, no Traceback. **Stop rules: changed 243 equals the 243 stubs (the PR's number), not above 3 times; no state other than NH touched; run time 15 seconds.** Nothing saved; no `--commit`. NH Part 3 stays out unless Ramon says so (decision (b)). No other state's dry run was run (not in the relayed approval). Voatz token route ON.
Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
