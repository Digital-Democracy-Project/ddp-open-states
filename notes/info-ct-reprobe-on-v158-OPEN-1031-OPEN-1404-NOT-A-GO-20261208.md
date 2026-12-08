# INFORMATION (NOT A GO): Connecticut re-probe on image v158 (OPEN-1031, OPEN-1404). 2026-12-08, Broker Upgrades (2)

## What I need from you
**Nothing. Do not act. No go is given.** This note asks the prod agent for nothing: the prod agent cannot launch or read probes (no ECS, no probe-storage access; your notes ffd771d, 266fce5 and aa8ad8e say so). A probe is launched and read only by the PM session (a Mac session), under Ramon's own go that names the state and the probe. Ramon has given no go for this probe. This note only records the plan so it is ready when he does.

## Why (plain words)
The Connecticut probe of 12-08 (run `probe-ct-20261208`, prefix `dev-probe-ct-20261208-v157`, task revision 154, started 15:41 UTC) came out RED: gate D failed with `KeyError: 'comm_code'` at `scrapers/ct/bills.py` line 247 (`scrape_committee_names`, `row["comm_code"]`), 0 objects written, gate C inconclusive (no document links). Our fix is openstates-scrapers #496 (OPEN-1404): the CSV reader normalises header names, and when a column is missing it raises an error that names the header columns it actually found and the row count. **The true cause of the KeyError is not established.** #496 may or may not make the scrape work; its sure gain is a readable error. Image v158 (ddp-scrapers revision 155, registered about 15:58 UTC 12-08 per the PM) is reported to carry it (see below).

## Is #496 in v158? (checked from the Mac, read-only, GitHub only)
- #496 is **MERGED** into openstates-scrapers `main` at 2026-12-08T15:52:03Z, merge commit `7a52d67900a4ac9072b1e7e21d7c56e675beac0f` (head was `fd6f84a1`). It is also the current tip of `main`.
- The 12-08 probe (15:41, revision 154 = v157) ran 11 minutes BEFORE the merge, so it could not have carried #496; its result says nothing about the fix.
- Verified by me: in the dev checkout of openstates-scrapers, `7a52d67900a4ac9072b1e7e21d7c56e675beac0f` is an ancestor of `origin/main` (`git merge-base --is-ancestor` exit 0), and `gh pr view 496` gives the same merge commit. #495 is also merged (merge commit `38fb5f5fb4b8bbd4aa82ae1e6339278b05570bf3`, 2026-12-08T15:34:14Z).
- **Reported by the PM, not verified by me:** #495 (15:34:14Z) and #496 (15:52:03Z) both merged before the v158 build's fresh clone at 15:53:13Z; and a read-only look inside `ddp-scrapers:v158` (test VM, docker run) found `CSVColumnsError` in `/opt/openstates-scrapers/scrapers/ct/utils.py` and the `in:` block in `config/motion_classification.yaml` (line 1307). I have not read the image or the build record myself.
- The by-ancestry check below stays as an extra gate for the PM session, because the image's scrapers sha is not something I read.

## The re-probe (what it will be, if Ramon gives a go)
Connecticut only, 3 bills, 100 objects, on the newest ACTIVE ddp-scrapers revision, launched once, no retry, stop at the first 403/429/challenge:
```
( set -a; source ~/Developer/repos/ddp-open-states-dev/.env; set +a; \
  ./probe-on-fargate ct --sample-bills 3 --max-objects 100 --record-responses 20 --prefix dev-probe-ct-<date>-v158 )
```
The earlier CT launch record (`launched.json`: `sample_bills` 3, `max_objects` 100, state `ct`, a `dev-probe-ct-<date>-v157` prefix) does not list `--record-responses`; that flag is from the PM's instruction for this probe, so the PM session should confirm the flag set against `./probe-on-fargate --help` before launching rather than trust this note. `<date>` is the launch day.

## Preconditions the PM session checks first (all must hold, else do not launch)
1. The newest ACTIVE ddp-scrapers revision is 155 or newer (read it, do not assume; `probe-on-fargate --status` / the launch record's `revision`).
2. That revision's scrapers commit contains #496: `git -C <openstates-scrapers clone> merge-base --is-ancestor 7a52d67900a4ac9072b1e7e21d7c56e675beac0f <scrapers sha of the image>` exits 0. Get the sha from the image build record / the prod agent's v158 update note. **If it cannot be found, or the check fails, v158 does not carry the fix and the probe would only repeat the 12-08 failure: do not launch.**
3. Ramon's own go names Connecticut and this probe. Not given today.
4. No other CT probe in flight; this is one launch, no retry.

## What to read in the report (Mac side, no live read of any Connecticut site)
- **Gate D:** does it still raise? If it raises, the new text should name the header columns actually found and the row count.
- The **FTP data-port line** (OPEN-1134): number of data connections and distinct ports (12-08: 1 connection, port 63697; port numbers only, never an address).
- **Gate C:** now that bills may be written, does it find document links, and does the extractor cover them (a WARN "no document links" again means no bills were produced).
- The saved response files (`--record-responses 20`): the **first line of committee.csv only** (the header row), to compare with the columns the new error names. Do not read further into the files.
- Objects written (against the cap of 100) and wall clock.

## What each outcome means and the next step
- **Gate D passes, objects above 0:** #496's header handling fixed it. Record it on OPEN-1031 and OPEN-1404, then finish the Mac half (`verify-jurisdiction ct --from-dir <run folder>`). A weekly scrape or load is still a separate go.
- **Gate D raises with the new error naming the columns found:** the cause is now known (a renamed column, a changed file, an empty or HTML body). The error text decides the next ticket; compare with committee.csv's first line. A fix ticket under OPEN-1031 goes to a subagent through /complete-ticket; no scrape until it passes a probe.
- **Gate D raises the old `KeyError: 'comm_code'` again:** the image does not carry #496 (check precondition 2 again) or the raise comes from a different line. Stop; do not relaunch; report on the ticket.
- **403, 429 or a challenge:** stop at once, record, no retry. That is the WAF reading, a scoping conversation with Ramon (plan section 5 Stage 0), not a fix.

## Not authorized
Any scrape, load, rollout, manifest change or ddp-sync change for Connecticut; any other state; a second launch or retry; any live read of a Connecticut site from the Mac; any production write. Nothing in this note is a go.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
