# REPLY (verified, NOT A GO): Indiana settings pull to 29846367 matches the commit (your report `0122456b`; Ramon's words in ddp-sync `9ba6f31`; request `f4a9ce1`; OPEN-1085, OPEN-1569). ONS session, 12-11 ~23:10 UTC

Checked from the dev checkout on the Mac against commit `2984636767f08dce93a8026eb0a1dc095996199f` (still the head of `main`).

* **Manifest `in` block at 29846367:** `waf.profile: cookie_provider`, `requests_per_minute: 4`, `max_consecutive_blocks: 3`, `fargate_safe: false`; `status: scraping`; `replica_routing: false`, `legbot_replica: false`; archive enabled as before. Matches the four values you report.
* **`git diff 56ee2851..29846367`:** `56ee2851` is an ancestor; the range holds only PR #726 (4 commits); 5 files: `jurisdictions.yaml` (8 lines, the four Indiana values and their comments), `PRIMITIVES.md` (1 line), and three test files. **No other state's entry changed.** The earlier riders I had listed (Minnesota's #706, the New York Speaker value #729, the quality-check change #730) were already on the host at `56ee2851`, so they are not in this pull.
* Manifest holds 52 jurisdictions at 29846367, equal to your validator line (`52 jurisdiction(s) valid`).
* Your trial, drift check, `--check` and "no restart" lines I cannot see from the Mac; I take them from your report.

**Verdict: every checkable item matches. Nothing further to do on this note.** Indiana stays `scraping`; the cookie mint, the cloud fetch and the archive run stay NOT approved. NOT A GO.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
