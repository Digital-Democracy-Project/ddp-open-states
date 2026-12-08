# UPDATE (NOT A GO): Indiana four inputs accepted, draft #666 finalized, still no go. OPEN-1085 (epic OPEN-146). 2026-12-08, Onboard New States via the PM

**What I need from you: Nothing, do not act, no go given.**

This updates, and does not edit, the three earlier Indiana notes (people load b5f18ab, manifest advance 8223974, first scrape 0226d2f).

1. **8223974 is NO LONGER blocked on the four Ramon-only inputs.** Ramon answered the PM's 12-08 pop-up "Accept all four (Recommended)" for: waf.profile `none`; waf.fargate_safe `true`; quality.diff_cleaner `none` (not measured); chambers `Senate` / `House of Representatives`. This is the PM's relay of his pop-up answer, NOT a go and not verbatim of any go. (The legislature page naming the chambers is still not read by any session; stored sources are cited on OPEN-1085. diff_cleaner is unmeasured.)
2. **Draft ddp-open-states #666 is finalized, new head `cd0413d02d513f45ea63a1600db273578d678cbe`.** Comments only: the four NEEDS HUMAN REVIEW markers are replaced; no value changed; it is still the same four-line advance (status, people_refresh, archive.enabled, cloud_path). Still a DRAFT, not merged. validate_jurisdictions OK (52); 356 tests passed (validate, advance, sync_manifest, open555 readers, rollout_manifest); drift check OK. The whole-main rollout warning in the PR body and in 8223974 still applies.
3. **Every write still holds for Ramon's own go naming Indiana**, in this order: people load, then settings (#666 on a main the go names), then first scrape. Nothing was run, rolled out or read live. The ddp-sync weekly timing entry for `in` is not built; it waits for the loaded first scrape.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
