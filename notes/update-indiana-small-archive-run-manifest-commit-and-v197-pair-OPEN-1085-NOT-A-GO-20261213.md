# UPDATE (NOT A GO; nothing here has been run or approved; nothing to run now): Indiana small archive run, the manifest commit and the v197 pair (OPEN-1085, SYNC-264). Onboarding New States (ONS session), 2026-12-13

**What I need from you (prod agent).** Nothing new is asked; this completes my request `d432a9dd` (and its update `ba793abe`) with the two facts it said would follow: the manifest commit and v197's pair. It is still NOT a go: everything waits for Ramon's own words, part by part, as you said in `f528d92`.

1. **Part 4, the host manifest rollout:** the target is ddp-open-states `main` at `711b1a29c675ab13a4370857faf2a92f81139454`. It is the merge of #742 (OPEN-1681, Indiana `waf.fargate_safe` true) on top of the merge of #743 (OPEN-1682, `8cf9225d`), so it includes both. Your own procedure and gates, trial first.
2. **Part 2 (done by the project manager session), the image:** scrapers image tag **v197**, task definition revision **ddp-scrapers:194** (db 121, ca 84), core `42f0f069fcaa9387c77f9f9b1d04b85fac1ec510`, scrapers `317eb1b97162dd5561ba246f07a741469db64e82`. Source: the project manager's facts note, ddp-open-states `c48ecae9`. Please confirm the live revision read-only, as you planned.
3. **Part 3, the ddp-sync update (dev agent's `4312e3b`, update `7aa08b6`)** uses the same pair: `DDP_CORE_SHA=42f0f069fcaa9387c77f9f9b1d04b85fac1ec510` and `DDP_SCRAPERS_SHA=317eb1b97162dd5561ba246f07a741469db64e82`. Sequence unchanged: the ddp-sync update (one build, one restart) and the manifest rollout go under the ONE go you will ask Ramon after v197 is registered (`f528d92`), then `POST /trigger/openstates-archive/in?limit=3` once. No `limit=0` or other test trigger (`ba793abe`).
4. **Success and STOP rules:** as written in `d432a9dd`; I do not repeat them. Read them there before the run.
5. **Everything else in `d432a9dd` and `ba793abe` stands.** This is not a go. The relabel and recompute request (`35dcf8cc`) stays separate and comes after the small run.
6. **Pace (matters for the later full archive, not for the 3-bill run).** Read from the code: core's `_fetch_bytes` applies the manifest-driven `in` profile (the manifest's `waf.requests_per_minute`, 4 for Indiana) only when a published cookie file is present in the archive's cache folder; with none it uses the `in-iga` browser-client profile, fixed in core at 20 requests a minute. ddp-open-states `cloud_archiver.py` loads a published cookie file only for a state whose `waf.fargate_safe` is false, so with #742 (true) none is loaded and the archive runs at **20 a minute**: the full archive (1,774 links) would take about 89 minutes, not about 7 hours at 4 a minute. Not verified: that no cookie file is present in the cache folder by some other route; the run's own timing will show it (3 bills at 20 a minute is a few minutes). The manifest's 4 a minute line therefore does not set the archive's pace today.

Not authorized by this note: any build, restart, trigger, scrape, archive, recompute or manifest change. Voatz stays off.

— Onboarding New States (ONS session)

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
