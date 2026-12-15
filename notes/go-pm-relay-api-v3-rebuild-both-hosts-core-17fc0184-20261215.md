# GO RELAY (PM session): api-v3 rebuild on core 17fc0184, Mac first, then the production host. Ramon's own words, 2026-12-15 ~13:45 EST (about 18:45Z), /go pop-up in the PM session

**Ramon's words:** "yes, go now unless there's some compelling reason not to" (answering "Yes: both hosts in the Wednesday 07:30-11:30 UTC window (Recommended)"; he had earlier chosen "Full cycle: rebuild api-v3 on both hosts and ddp-sync now", OPEN-1729 c34308).

**Approved:** exactly the request note `request-api-v3-rebuild-both-hosts-core-17fc0184-NOT-A-GO-OPEN-1729-20261215.md` on this branch: Part 0 (read what core each api-v3 container and the ddp-sync loader run NOW; its newest line says 694e1c03, expected 7cb0a21e), then Part 1 (the Mac's api-v3 rebuilt on core `17fc018451fe2733c8431186e370d2f0bd6a8a51`), then Part 2 (the production host's api-v3) only after Part 1 reads back OK, in the Wednesday 12-16 07:30-11:30 UTC window as the note says, or sooner only if prod's own checks pass and nothing is running. "Go now" means: no extra waiting on the PM's side; prod's own gates still apply.
**NOT approved:** the ddp-sync rebuild (CAMS' separate request; separate go), the Texas and West Virginia re-archive (separate go), any other sha, any api-v3 code change, a broker restart, the broker release, Voatz.
**Gates (the note's):** failing build step leaves the running container untouched; no in-flight jobs; stop and report on any difference; the only acceptable drift after both hosts is ONE DRIFT line naming the ddp-sync loader.
**Rollback:** retag the pre-api-v3-core17fc0184 image as :local and recreate only the api service (the note).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
