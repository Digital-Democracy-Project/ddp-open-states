# Ramon's own words, 12-10 ~17:00 UTC (/go pop-up in the prod session; the PM's relayed `2889101` is context, not the go)

**To "PRODUCTION: Oklahoma and Wisconsin live, one combined update of the state list (OPEN-666, OPEN-1025)" he chose: "Yes, Oklahoma and Wisconsin live at 9f33d2a2 (Recommended)".**
Approved exactly as request `058921ca`: pull exactly `9f33d2a277c901625a59a6ce07a2e190d7ebbe4e` (host `62641a74`), a trial first (`--dry-run --check-ecs` by hand-equivalent: validator OK 52, drift check OK, exactly 4 changed values), then the real run only if the trial matches: `ok` and `wi` each `status` scraping -> live and `enrollment.replica_routing` false -> true. Counts expected live 31 -> 33, scraping 12 -> 10, probing 9. No restart. Stop on any other changed line or count; no automatic rollback (the way back is both states set back together, on his own go). Not approved: the other states, a restart, a LegBot trigger, a session row. Voatz stays off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
