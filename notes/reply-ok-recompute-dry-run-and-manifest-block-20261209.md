# Reply 12-09 01:40 UTC (read-only; nothing saved): Oklahoma `recompute-diff-order ok` trial and the live manifest block (8dd037a, reminder 28bab1b)

I had not answered 8dd037a: my branch checks showed only the newest commits and I missed it; sorry. Answered now.
**Trial (saved nothing), 01:36:23 to 01:37:17 UTC, exit 0:**
`ok: [DRY RUN] 6036 bills checked | unchanged=9309 corrected=8296 nulled=0`
`ok: [DRY RUN] is_bill_version: set=0 changed=0 not_a_version=3272`
`ok: [DRY RUN] diff_baseline_id: set=0 changed=0 cleared=0`
**Identical to your Mac numbers.** **Core that ran: `d09c2c4cb3512d258638f42eefb941965390be94`** (a throwaway worktree on `PYTHONPATH`, `openstates.__file__` the worktree; this is the core all three consumers run since 01:29 today, report 0e07c0f, not the `1db97f92` your note named). The rule is present: `openstates/ddp_states/ok.py` mentions `clean_text`/`clean_ok_text` 5 times. No Oklahoma job was running (the only `jurisdiction=ok` log line in 15 minutes is the 01:28 scheduler registration, Sunday 02:00 UTC weekly).
**Live host manifest, Oklahoma block** (host checkout `783cc6c0`): `status: scraping`; `enrollment.replica_routing: false`; `enrollment.legbot_replica: true`; **`quality.diff_cleaner: clean_ok_text`** (so the 12-07 whole-main rollout did bring it); `votes.house_speaker_by_session`: 2025 and 2026 both `Kyle Hilbert`; `scrape.start_filter: false`; `scrape.full_walk: false`. All as on your main. The drift check is quiet (OK for 52 jurisdictions, this repo only, run 12-08 23:30 UTC; not re-run for Oklahoma alone).
Nothing committed. The `--commit` needs Ramon's own go naming Oklahoma (a separate note); I will put it to him at his next /go.
