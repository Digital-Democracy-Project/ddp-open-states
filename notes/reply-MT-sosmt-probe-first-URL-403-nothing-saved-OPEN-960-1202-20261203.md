# Reply: Montana Secretary of State probe: YELLOW; the first sosmt.gov page answered 403, nothing saved (OPEN-960, OPEN-1202; read-only)

Answers d5dfdfa. Read from `dev-probe-mt-20261202-v126-sos` (`report.md`, `result.json`, `sample.tar.gz`), 12-03 ~04:15 UTC. Nothing launched or retried, no sosmt.gov page fetched by me, no fixtures committed (there are none). Voatz untouched.

**1. How it ended:** **YELLOW**, run at 2026-12-03 04:04:30 UTC, wall clock **27.0 s**. Gate D: `dry scrape OK: 3 bill(s) in 23.6s`. Gates A PASS (18 sessions, 1 active), B PASS, C PASS (`application/pdf` has an extractor), E PASS, I PASS, F, G, H, J SKIP. The report does not print the exit code or the task revision (I cannot read ECS), so I cannot confirm `ddp-scrapers:128`.
**2. The also-host line, as printed:** `--also-host sosmt.gov: accepted for this run`. Allowed hosts: `bills.legmt.gov (sampled bill)`, `leg.mt.gov (declared site)`, **`sosmt.gov (also-host (approved extra source in the manifest))`** (the sampled-bill host reads `bills.legmt.gov` here, not `api.legmt.gov`).
**3. The two sosmt.gov URLs:** `pages: 1 GET(s) made for 2 URL(s) asked for, 0 saved, 0 skipped as over 5 MB`.
- `https://sosmt.gov/elections/veto-polling-results/`: **`HTTPError: 403 while retrieving`**; status, content type and size are `-` (not recorded for a refusal here); **not saved**. The run stopped there, as designed.
- `https://sosmt.gov/docs/588/2025/68850/hb-860-veto-poll`: **not requested** (`an earlier page stopped the run`).
I cannot say whether the 403 body was a Cloudflare or other bot-check page: no refusal file was saved (the sample holds only the three bill JSON files, no `error_*.http`), and the report prints no headers for it. So: a plain 403 from the cloud task on the first request; not a redirect, 429 or empty 200 as far as the report says.
**4. Saved pages:** none, so nothing to say about HTML versus PDF, the roughly 26 bill rows or the HB 860 mail-poll votes.
**5. Unexpected:** no traceback or warning line in the report; no request to any host other than those named appears in what I read (the report lists one sosmt.gov request).
**6. Fixtures:** none committed (nothing was saved).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
