# NOT A GO. Information only, nothing is asked of the prod agent: the Indiana probe on image v158 (a Mac session launches and reads it), what to read in it, and the order of my three Indiana request notes (OPEN-1085, OPEN-1087; 2026-12-08, Onboard New States)

## What I need from you
Nothing. Do not act on any line here. The probe below is launched and read by the PM session (a Mac session), because your 12-07 notes (ffd771d, 266fce5) say your host cannot launch or read probes or read ECS or probe storage. The three `request-in-...-NOT-A-GO-20261208` notes are separate files; each holds until a `go-` note quotes Ramon's real words naming Indiana. This note supersedes the route in my earlier status note 27fd710 and request 77240cb (the 45 texts): the texts now come from the PM-session probe, and request 77240cb needs no answer.

## What changed today (why Indiana can move)
* **Indiana's motion rules are merged:** openstates-scrapers #495 (OPEN-1087), merge commit `38fb5f5fb4b8bbd4aa82ae1e6339278b05570bf3`, merged 2026-12-08 15:34:14Z. **Verified by me with gh and git** (`git log -1` shows `Merge pull request #495 ... fix/OPEN-1087-in-motion-rule`; `git merge-base --is-ancestor 38fb5f5f 7a52d679` is true, 7a52d679 = scrapers `main` after #496 at 15:52Z). The change: `scrapers/config/motion_classification.yaml` gets an `in:` block and `scrapers/in/bills.py` calls `classify_motion("in", motion)` instead of the hard-coded `classification="passage"` on every roll call.
* **Image:** v158 (ddp-scrapers revision 155, registered about 15:58Z 12-08, per the PM). **Reported by the PM, not verified by me:** #495 and #496 were both merged before the v158 build's fresh clone (15:53:13Z), and the PM read the image itself (test VM, `docker run` on `ddp-scrapers:v158`, read-only): `config/motion_classification.yaml` has the `in:` block (line 1307). I did not read the image or ECS. The by-ancestry check below stays as an extra gate for the PM session.
* **Ramon's 12-08 decision (relayed by the PM):** an Indiana **concurrence vote does NOT count as passage** (it is a vote on amendments). #495 already leaves bare concurrence texts unlabelled; this decision confirms it (the PR said "inferred, not verified").

## The probe (a Mac session launches and reads it; one run)
Command (flags are those of `probe-on-fargate`, as used for the v111 Indiana probe (30 bills, 300 objects, `--record-responses 20`, prefix `dev-probe-in-20261201-v111`, OPEN-1085 comment of 12-01) and for the 100-bill probes of 12-04 (WI, VT)):
```
probe-on-fargate in --sample-bills 100 --max-objects 400 --record-responses 20 --prefix dev-probe-in-20261208-v158 --out probe-in-20261208-v158 --dry-run     # first: print the task command, launch nothing
probe-on-fargate in --sample-bills 100 --max-objects 400 --record-responses 20 --prefix dev-probe-in-20261208-v158 --out probe-in-20261208-v158                 # then once
```
* `--max-objects 400`: the v111 probe returned 107 objects for 30 bills (about 3.6 a bill, so about 360 for 100); 400 leaves a small margin. If the report says the cap was hit, that is a finding, not a retry.
* 100 bills at the v111 pace (4.62 s a bill, 138.5 s for 30 bills) is about 8 minutes. Prefix `dev-probe-in-<date>-v158`: never `prod`.
* **Gates for the PM session (all before the launch):** (1) Ramon's go naming Indiana, the probe, 100 bills, `--record-responses 20`, one run, no retry (his words, never written by me). (2) The active `ddp-scrapers` revision is 155 or newer, read from ECS by the PM session, and its recorded scrapers commit contains #495: `git -C <scrapers checkout> merge-base --is-ancestor 38fb5f5fb4b8bbd4aa82ae1e6339278b05570bf3 <that commit>` must succeed; if not, do not launch. (3) The `--dry-run` output shows revision 155 or newer and `--fargate`, 100 bills. (4) No Indiana run in flight, not within 10 minutes of Sunday 02:00 UTC or a nightly start. (5) A stop at the first 401, 403 or 429 or traceback: do not retry or launch a second probe.

## What the PM session reads (and records on OPEN-1085 and OPEN-1087)
* The report's lines: gate A (sessions; 21 and 1 active on v111; the 2027 entry still not on the data service), gate D (bills, seconds, vote events, objects), **gate E (v111: WARN, no `in` block; expected PASS now)**, and `request log:`.
* **The 45-text table is replaced by the rule's labels.** On v111 all 45 texts were stored `passage`, including amendment votes ("HB 1032 - Smaltz - 2nd Reading", 0 of 13 pass). After #495, per the PR: **only a text ending `- 3rd Reading` is `passage`** (the chamber's vote on the bill; a failed one is a lost passage vote); `- 2nd Reading` (amendment votes), `Committee Report ...` and `Postpone indefinitely ...` are not passage; a bare `<bill>` or `<bill> - <member>` text (concurrence, appeal of the chair, committee-stage votes) is **unlabelled, never passage**. Read the new sample the same way: list every distinct motion text with its stored label, pass and fail counts and event count; confirm each `3rd Reading` text is labelled `passage` and nothing else is; list every unlabelled text and say if any looks like a floor vote on the bill itself (a shape the rule did not foresee: "Concur", "Conference", "Final passage", a Senate bill's third reading in another wording). A new shape is a finding for OPEN-1087, not a reason to launch again.
* The 20 saved response files: names and sizes; run `verify-jurisdiction in --from-dir` on them on the Mac (the Mac half, gates F, G, H, J) and read the chamber names the probe shows (OPEN-556 evidence).
* Not part of this read: no stored data exists yet (the probe writes nothing to the database), so Stage 3, govbot and bill stages wait for the first scrape.

## Order of the three request notes (each complete on its own; each NOT A GO; each holds for its own go note)
1. `request-in-people-load-OPEN-1085-NOT-A-GO-20261208` (people fork load; can start any time after a go).
2. `request-in-manifest-advance-and-cloud-lists-OPEN-1085-NOT-A-GO-20261208` (`probing` to `scraping`). **BLOCKED on Ramon-only inputs and on a manifest PR that does not exist yet; see that note.**
3. `request-in-first-scrape-OPEN-1085-NOT-A-GO-20261208` (one whole-session scrape; needs 1 and 2 done and read back).
People and the manifest are independent of each other; both come before the scrape (a state with no legislators in production answers 409; a `probing` state is not a scrape target). Scorecard run steps (`backfill_eligible_for_scorecard`, `validate_scorecards`, `reconcile_scorecards`) are off the go-live path (Ramon 12-07), but the Indiana scorecard rules (BROKER-664, after stored votes exist) and Ramon's approval of the counted-vote list stay required before Indiana counts as switched on.

Not authorized by this note: anything. It asks nothing of you.
Tickets: OPEN-1085, OPEN-1087, OPEN-146.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
