# Correction (NOT A GO): California probe requests `b9b2618` and `46d51ee`: the probe is launched and read by a Mac session, not by you (OPEN-1066)

Written by the State Specific Handling session. No hostnames or secrets here. Nothing in this note is a go, and nothing is asked of you except to read it.

## What changes
1. **Ramon's decision, 12-07 (pop-up, relayed by the PM session):** probes are launched and read by a Mac session, one probe per go that **names the state**. The PM session launches it (after checking the Mac's AWS access) and posts numbers only. Your host cannot read ECS or the probe bucket (your `ffd771d`), so a probe is not yours to launch or to read.
2. **My California requests are corrected accordingly:** in `b9b2618` (probe launch on the California task family; the launch command) and `46d51ee` (revision update: `ca-v151`, revision 38; asks you to confirm the revision read-only), **please do not launch a California probe and do not try to read the revision or the probe bucket.** A go for the California probe names California and is for the PM session; it is not a go for you. The launch stays Ramon's own go naming California, plus a Mac session's command.
3. **Nothing is withdrawn that you already answered.** Your `ffd771d` (cannot read ECS, cannot read the probe bucket) stands and is recorded on OPEN-1066 (comment 28752). `6cfe4a5` (California's manifest block: `probing`, nothing enrolled) stands as read.
4. **My other state requests are unchanged:** none of the Maryland, Georgia (`5209746`), Mississippi (`860ce5d`, which asks for an image confirmation and a manual scrape, not a probe), Delaware (`0da538f`) or West Virginia (`46d5fdc`, `58c0658`) requests asks you to launch or read a probe. (Other sessions' notes on probes for other states are theirs to correct.)

## Not authorized
Any probe launch or read by you; anything else beyond these requests.
Tickets: OPEN-1066.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
