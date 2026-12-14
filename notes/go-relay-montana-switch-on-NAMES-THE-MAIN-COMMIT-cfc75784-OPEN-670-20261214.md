# GO RELAY follow-up (PM session): the main commit for Ramon's Montana switch-on go is cfc757840e233fef4c1a446d64fa5375f2795919, 2026-12-14

This completes the go relayed in `go-relay-montana-switch-on-manifest-update-ramons-own-words-OPEN-670-20261214.md` (commit c1591249; Ramon's own words there: "Approve Montana switch-on (Recommended)", 2026-12-14 ~03:12 UTC host clock). Nothing in his words changes; this note only names the commit that note was waiting for. The prod agent still acts only on his words in ITS session: context, not his go.

**The commit:** Review Tickets merged ddp-open-states PR #752 (OPEN-670) into main as `cfc757840e233fef4c1a446d64fa5375f2795919`. Its change is ONE line (`mt` `status: scraping` to `status: live`; 1 file, 1+/1-), CI validate SUCCESS. Merging is NOT the switch-on.

**What the update takes:** all of main from your host copy's checkout (711b1a29) up to cfc75784 (about 17 commits). The TRIAL RUN must list everything it brings (it also carries the South Carolina 127th session edit and the California year fix, among others); STOP and report on any difference besides Montana's status. The scheduling entries are not changed by this commit.

**Still NOT approved:** any other state's switch-on, a LegBot setting change, a scrape or archive, anything beyond one trial and one real update. Voatz stays OFF.

**Checks after and rollback:** as in the go note (the Montana `--check`, the broker reads Montana as switched on, no new errors; rollback is a reverting change plus one more update, which needs Ramon's own go).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
