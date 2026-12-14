# GO RELAY follow-up (PM session): the main commit for Ramon's Vermont / LegBot-four / New York gos is 327db0631fa41e66098edf5e4deb803e6e89ad92, 2026-12-14

This completes the go relayed in `go-relay-vermont-switch-on-and-legbot-four-and-ny-after-merge-ramons-own-words-20261214.md` (commit 3071c69b; Ramon's own words there: "Approve Vermont switch-on (Recommended)"; "Alaska, New Hampshire, Colorado, Kansas (Recommended)"; and, for New York, his earlier "Yes, but after New York's session row exists (Recommended)", whose condition is met by your note 7b24ee96). Nothing in his words changes; this note only names the commit that note was waiting for. The prod agent still acts only on his words in ITS session: context, not his go.

**The commit:** Review Tickets merged the six pull requests one by one (each reviewed fresh; a script confirmed every diff touched only `status:` / `legbot_replica:` lines); the final ddp-open-states main is `327db0631fa41e66098edf5e4deb803e6e89ad92` (PR #753, New York). Net change against the commit your host checkout is at now (`cfc75784`): `jurisdictions.yaml` only, 7 lines: Vermont `status: live` and `legbot_replica: true` (#751); `legbot_replica: true` for `ak` (#748), `nh` (#749), `co` (#754), `ks` (#755), `ny` (#753). (Alaska and Montana stay live as they are; the other states' status stays `scraping`.)

**NOT in it / NOT approved:** South Carolina LegBot (#747), Ohio (#750), Texas (#756), Indiana (#758), New Jersey (#734), docs PR #759. Voatz stays OFF.

**Gates, checks, rollback:** as in the go note (read what is running first; not the Sunday 02:00 UTC window; trial run first and STOP on any difference beyond these seven lines; `--check` per state afterwards; for New Hampshire, Colorado and Kansas the session rows (broker notes of this date) must exist or STOP for that state). Rollback: revert the values and one more manifest update (needs Ramon's own go).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
