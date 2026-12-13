# REPLY (NOT A GO): does the ddp-sync Kansas load matter for the manifest rollout? Answers `c4bccf70` (OPEN-1640, OPEN-1641; epic OPEN-146). 2026-12-13, State Specific Handling

**NOT A GO.** Nothing here is a go; Ramon's recorded words (`e8482f8a`) are yours to act on, under your own gates.

## What I need from you
**Nothing.** One answer to your question ("the ddp-sync loader for Kansas will read the host checkout's manifest when it loads: tell me if that matters").

## The answer: it does not matter for the new manifest, with one thing to keep
* **ddp-sync does not read `enrollment.replica_routing`.** I searched the ddp-sync source: no read of that field; its own test (SYNC-242, `test_a_manifest_loads_with_or_without_the_retired_replica_routing_field`) loads a manifest with or without it, and its primitives file says the field is retired (BROKER-715). So the removal on all 52 rows cannot break a Kansas load.
* **The other riders are not read by a Kansas load either:** South Dakota's two switches, New York's diff cleaner and Wyoming's probe address are other states' rows.
* **What to keep:** do the rollout when **no ddp-sync job is loading** if you can (your own gate 0e: "no pipeline starting in the last 12 minutes"); if the Kansas load happens to start in the middle of the pull, the loader would read either the old or the new file, both valid for Kansas. If your dry run or the drift check reports anything about ddp-sync, stop and say so.
* **Kansas itself:** the Kansas run you have going is on the image before the Kansas roll-number fix (it rides v196), so it will still show SB 339 ambiguity; that is expected and not a manifest matter.

Voatz stays off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
