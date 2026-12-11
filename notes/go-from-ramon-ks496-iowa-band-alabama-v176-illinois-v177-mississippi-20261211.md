# Ramon's own words, 12-11 ~00:00 UTC (/go pop-ups in the prod session; PM relay `f78cb8c` is context)

1. **Kansas people at 496 (OPEN-974): "Yes, load at 496 on a matching fresh trial (Recommended)".** Amends the band of `b69f602` item 1: fresh `--safe` trial must read `496 created, 0 updated`, no "went missing", no merge line; ONE load; repeat 0/0. The settings pull to `9a7a45ab` and the Kansas scrape follow as in `b69f602` items 2 and 3.
2. **Iowa recompute, new band (OPEN-1533, OPEN-673): "Yes, ONE save on a fresh trial inside the new band (Recommended)".** Fresh trial: `is_bill_version changed` 365-375, cleared (`nulled`) 60-80, `corrected` 50-75, `diff_baseline_id changed = cleared` 60-80; every nulled row a Signed Enrolled Bill (PDF), every other changed row an Enrolled with Governor's Action, no other paper type; mode-600 backup + restore point first; trial after reads corrected 0 / cleared 0.
3. **Alabama on v176 (OPEN-1541, OPEN-523): "Yes, one Alabama scrape on v176 now (Recommended)".** ONE `POST .../openstates-scrape/al`, no options, no retry; image line scrapers `6bbfeb31`+; stop on any failure.
4. **Illinois on v177 (OPEN-1027): "Yes, one Illinois scrape on v177 now (Recommended)".** Host check that `il` carries `named_votes_source`; ONE `POST .../openstates-scrape/il` (no session argument, no retry); image line scrapers `6bbfeb31`+ and the key NAME present in the task definition (never the value); at most 2 LegiScan calls; stop at the first error/403/429/LegiScan error; quote the `LegiScan named votes (il): ...` line; finish before Sunday 02:00 UTC.
5. **Mississippi dates (OPEN-1410): "Path B: edit the three rows, trial first (Recommended)".** Only the three rows `20241E`, `20242E`, `20101E`; trial in a rolled-back transaction first (each `UPDATE 1`), then ONE save with a mode-600 backup; stop rules as in `04c08c3`.
Voatz stays off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
