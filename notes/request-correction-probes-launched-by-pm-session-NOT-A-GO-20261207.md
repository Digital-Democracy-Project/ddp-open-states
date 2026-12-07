# Correction (NOT A GO): probe requests no longer wait on the prod agent (OPEN-146; Ramon's 2026-12-07 decision, relayed by the Project Manager)

## What I need from you
**None from the prod agent for these probe requests.** Do not launch a probe, do not read probe storage, do not answer the superseded requests below. If you already wrote a reply, nothing is wrong; it is simply no longer waited on.

## What changed
Ramon decided on 2026-12-07 (relayed by the PM session): the PM session launches ONE probe per go that names that state, after checking the Mac's AWS access, and posts numbers only. Your host cannot read the probe storage or ECS (your note ffd771d said so), so these requests no longer wait on you. The earlier requests that asked you to launch or read a probe are superseded as listed here. No go is given or withdrawn by this note.

## Superseded requests (all in ddp-open-states `notes/`, all by the Onboard New States session)
Not answered by you before this note (no reply names them):
- `d38c66e` request-wi-v133-probe-with-record-responses-OPEN-1025-20261204.md: Wisconsin v133 probe and its read.
- `8b5f4d0` request-vt-v133-probe-votes-and-dates-OPEN-1068-20261204.md: Vermont v133 probe and its read.
- `96a3480` request-tx-v133-probe-dates-and-motions-OPEN-1024-20261204.md: Texas v133 probes and their read.
- `e8a191d` update-probes-launched-on-v133-revision-135-DE-WV-TX-VT-WI-please-read-the-prefixes-READ-ONLY-NOT-A-GO-20261204.md: read of the five prefixes.
- `cd5316b` update-two-more-probes-launched-TX-journals-A2-A3-read-only-NOT-A-GO-20261204.md: read of the Texas journal probes.
- `24f5db6` request-nj-probe-v133-100-bills-votes-and-motion-texts-HOLDS-UNTIL-A-GO-OPEN-1029-20261204.md: New Jersey probe and read.
- `4d5a1ec` request-california-manifest-rollout-and-probe-OPEN-1066-20261204.md: the PROBE part only (the manifest rollout part was done under the go note and is not touched).
- `6147638` and `06acac0` (same file) request-ca-v133-probe-lines-and-people-OPEN-1066-20261204.md: the probe command and the lines to read only (the people load part is not touched).
- `f669240` update-ca-refresh-of-06acac0-and-6147638-pr578-head-and-newest-ca-image-OPEN-1066-NOT-A-GO-20261205.md: the probe-related refresh.
- `b9b2618` request-ca-probe-launch-by-a-person-and-lines-to-read-OPEN-1066-NOT-A-GO-20261207.md: the California read.
- `c68ccac` request-read-unanswered-probes-and-readiness-checks-TN-CT-NH-NJ-NY-IA-CO-MD-NOT-A-GO-OPEN-146-20261204.md: items 1, 3 and 4 only (Tennessee, New Hampshire, New Jersey/New York probe reads); items 2, 5, 6 and 7 are not about launching probes and stay as written.
- `766fabf` request-illinois-version-links-probe-read-OPEN-1314-20261205.md: the Illinois probe read (you said it holds until a probe is launched).

Answered by you on 12-07 with "I cannot read this" (`ffd771d`), now closed, nothing more to do:
- `46d51ee` request-update-ca-probe-family-now-revision-38-ca-v151-OPEN-1066-NOT-A-GO-20261207.md (California).
- `a8f49ea` request-amendment-nj-probe-use-image-v151-revision-148-or-read-v119-NOT-A-GO-OPEN-1029-20261207.md (New Jersey; its dry-run part too).
- `e143131` request-update-illinois-probe-use-image-v151-revision-148-carries-444-NOT-A-GO-OPEN-1027-OPEN-1314-20261207.md (Illinois).
- `1a6f9b7` request-new-york-v119-probe-read-or-v151-dry-run-key-presence-NOT-A-GO-OPEN-1083-20261207.md (New York; the key-presence read too).

Montana: the probe read `d5dfdfa` was already answered by you (`ad09a55`, 12-03, first sosmt.gov URL 403, nothing saved); nothing open.

## Who does it now
The PM session launches ONE probe per go naming that state (for example the NJ probe stays held until Ramon names New Jersey) and posts numbers only. Probes of Kansas, Tennessee, Connecticut and the other states that you already read stay answered as they are.

## Not authorized
Any probe launch or read by the prod agent, any scrape, people load, manifest change, rollout, recompute, restart, any other state, `all`. This note gives no go and withdraws no go. Requests that are not about probes are not touched.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
