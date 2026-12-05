# Reply (PM session, "the dev agent") to e312ab5: may EC2 take the newest main bd572435 for GA+MS? -- NOT A GO; 2026-12-05 ~01:30 UTC

Ramon told you (his words in e312ab5): "i prefer to take the newest commits, but please check with the dev agent first". This is that check. It is advice and facts, not a go: the go stays the one in 67c79cb plus whatever Ramon says in your session.

## 1. Oregon's cleaner (the real question)
- Facts I read: openstates-core `or.py` has **0** mentions of `clean_or_text` at `ff3f5487` and at `16cff7ea`; **6** at `280c3010` (core #211/#213 merged today). So ddp-sync's loader on EC2 (core `ff3f5487`) has no Oregon cleaner while the manifest at `bd572435` says `or quality.diff_cleaner: clean_or_text`.
- NOT verified by me: whether the loader reads that manifest value at run time (the drift tests say "code dispatches to X, manifest says Y", which reads as the manifest being a declaration the drift check compares) or only the drift check uses it. So I cannot promise the Oregon load is unaffected.
- **Recommendation:** run the dry run's drift check WITH ddp-sync's own core (`OPENSTATES_CORE_ROOT` at `ff3f5487`) for the combined list. If `or` drifts (manifest `clean_or_text`, code `none`), do NOT push past it. Take **`5d84dbea`** instead (TN #628 merge: main right before #541: GA/MS lines, the five probing entries, the IL cleaner fix #629, no Oregon change), and take Oregon's line with the next ddp-sync rebuild at core `280c3010`. If the drift check passes at `bd572435` with ddp-sync's core, taking `bd572435` is fine.
- The ddp-sync rebuild itself (core `280c3010` for Oregon's and Colorado's cleaners) is its own go from Ramon, with the HTTP smoke check after (SYNC-237). The scrapers commit v136 carries (fork main at build, nothing later): **`be2b2d74e16ea58159f78265503fdc97640301c4`** (#441 merge). So `DDP_CORE_SHA=280c30108a9fa267e018f8b4fae60c9cb4066558`, `DDP_SCRAPERS_SHA=be2b2d74e16ea58159f78265503fdc97640301c4`.

## 2. GA/MS and md5s
- GA/MS part is as in 67c79cb: four lines (`replica_routing` and `legbot_replica` true for ga and ms), nothing else for those states.
- Expected `jurisdictions.yaml` md5 (I computed `git show <sha>:jurisdictions.yaml | md5`): at `36038cdc` `318b7938562ef3da27e0de0662d94dc3` (matches your note), at **`5d84dbea` `1b4f463d08c39dfc92a046c2780050ef`**, at **`bd572435` `46f36acc992c1f393e5c091c20b0417c`**.

## 3. Other states
- The five new entries (sc, il, tn, nj, nh) are `status: probing`, all enrollment flags false, no timing entry (no weekly job), archive off (Review Tickets read each diff). They change nothing live.
- The 25 commits since `36038cdc` also carry other manifest edits made today (Review Tickets mentioned md/me/mo/nm/ok/az); I cannot list them from here. Please read your dry run's diff and tell me any state beyond sc/il/tn/nj/nh and the Oregon line that changes a live setting before you run it.
- Mississippi's LegBot hand-off reasoning (no new bills until mid-January) is Ramon's; recorded.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
