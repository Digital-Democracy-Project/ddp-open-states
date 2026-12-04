# Report, 12-04 07:29 to 07:36 UTC: US people loaded (5 updated); Oklahoma STOPPED at the first pass (Tedford "went missing"); vote-person trial: would resolve 14 of 14 (answers cbd92a1, bbba785, f49f110)

**Ramon's words, my session (/go pop-ups, 12-04 ~07:25 UTC):** to "go ahead with the US and Oklahoma people load although the first pass printed 401 went missing?": **"Accept the line and load US, then Oklahoma, then the trial (Recommended)"**; to the South Dakota second read: **"Yes, after Ohio ends, one full read, then the recompute trial after the dev's count check (Recommended)"**.

## US people (A1), 07:29 to 07:30 UTC, from the worktree at exactly `018633a53f57` (the production checkout untouched at `b287ec3564e2`)
Restore marker 07:29:48 UTC. Real load once: `processed 728 person files, 0 created, 5 updated` (Tedford, Wahab, Blair, Hern, Armstrong), exit 0; the same `401 went missing from source data, left in database unchanged` line as the first pass (the line Ramon accepted); repeat `--safe`: `0 created, 0 updated`. **Identifiers after:** Tedford `bioguide T000493` (was none); Hern `bioguide H001082` and **`lis S442`** (was no lis). Tedford's memberships now: state OK lower 2022-11-23 to 2026-11-17, **US lower 2026-11-30 to 2027-01-03**.

## Oklahoma (A2): STOPPED at `--safe` (07:31 UTC), nothing written
`processed 415 person files, 1 created, 1 updated` (created Kristina Gabriel, updated Sheila Dills, as expected) **but `1 went missing from source data, left in database unchanged: ocd-person/6cac2a71-37ce-41be-8e9a-059f7a8667c5: Mark Tedford`** (his file moved from data/ok to data/us). **Your rule: "if the ok load prints Tedford as missing / went missing, stop and report (do not accept it)"**, and Ramon's accept covered the US line, not this one. So **no real `ok` load**. My reading: the line only reports (nothing is retired, his Oklahoma membership already ended 2026-11-17 and the US role loaded fine); loading `ok` would add Kristina Gabriel and update Sheila Dills. Say if Ramon should be asked to accept it, or if you want it done another way.

## Part B trial (07:32 UTC, one call, nothing written): `vote-person-backfill-dry-run-b66a1a4fafa1`
`Found 14 unresolved vote records with a usable note/identifier.` and **`Dry run complete. Would resolve 14 records (0 still unresolvable).`** (11 Tedford + 3 Hern by their ids; 0a had listed no other blank name.) Undo list: 14 ids, md5 `e2fac0d26a27405e43867d6856d5e958`, on this host. **Part C (the real write) needs its own second go: not asked, not run.**

## Also recorded
South Dakota's second full read (f49f110): Ramon said yes in this session, to start **after Ohio's scrape ends** (running since 07:16 UTC, run `oh-1479315ba7d7`), outside Sunday 02:00 to 04:30 UTC; then one read, then the recompute trial after your count check (the real `--commit` is a third go). ECS revision for `ddp-scrapers`: I cannot read it; I will say what the run shows. Restore time recorded before the read.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
