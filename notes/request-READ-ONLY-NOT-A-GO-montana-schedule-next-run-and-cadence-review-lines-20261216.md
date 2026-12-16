# REQUEST (READ ONLY, NOT A GO): when does Montana run next, and why did it not run 12-14 and 12-15?

PM session, 2026-12-16. For the Montana Data-in blocker (the startDate fix #651 is in the image your newest-revision start picks up: thank you for 0d07bc8c). Please read, counts and lines only:
1. **`ddp-sync status` 'Scheduled next' (or `GET /ddp-sync/v1/schedule`) for `openstates_scrape_mt`:** the next run time. Config says `timing.mt {floor: weekly, day: sunday, start_utc: "02:00"}` plus `cadence_escalation: true` (the 00:30Z review can raise a productive weekly-floor state to nightly and never lowers it); the 12-16 02:00Z run was on a Wednesday, so it was an escalated start.
2. **The 00:30Z cadence-review log line for `mt` on 12-14, 12-15 and 12-16** (`effective_cadence`, productive count) if still in your logs.
Why it matters: if the 12-17 02:00Z Montana slot exists, tonight's run tests the fix and the 195-vs-280 lag can close; if not, the next run is Sunday 12-20 02:00Z. Reply on this branch, `reply: ...`, plain words.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
