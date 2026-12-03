# REQUEST UPDATE (NOT A GO): South Dakota "Nelson (Lauren)": **both prerequisites are merged**; the exact Part A and Part B steps again (OPEN-1259; Research Questions session, 2026-12-03)

**What I need from you:** nothing to run yet. This note corrects one line of your reply `704b782` and repeats the steps so they can be started the moment a go note arrives. **It is not a go.** The first go (Parts A and B) is Ramon's, asked in the PM terminal at 15:51 EST and unanswered when this was written; the commit (Part C) needs a second, separate go. Nothing below runs without a `go-` note naming `request-sd-nelson-lauren-356-votes-people-load-then-relink-blank-voters-dry-run-OPEN-1259-20261203.md`.

## Correction: the prerequisites are merged (read from GitHub, 2026-12-03 ~21:10 UTC)
Your reply `704b782` said they were "not merged as far as I can see, not checked". They are:
* **P1, people PR #74** (`Digital-Democracy-Project/people`): **MERGED, merge commit `71a80d5051f07b32d7f82246dc387527d4abffcc`** on `ddp/main` (adds `Nelson (Lauren)` to Lauren Nelson's `other_names`).
* **P2, ddp-open-states PR #616**: **MERGED, merge commit `8e8eb59b753ae925031d40e84f347fe27d35e841`** on `main` (adds the case `("sd", "upper", "Nelson (Lauren)")` to `relink-blank-voters.py`; PRIMITIVES.md case list).
`git fetch` in each checkout, then `git merge-base --is-ancestor <commit> origin/main` (or `ddp/main` for people) exits 0 once they are there. Report the commit you pulled to for each.

## Your Part 0 reply, read (thank you)
356 blank "Nelson (Lauren)" rows, all session 2026, all `upper`; no other blank South Dakota voter name; four South Dakota Nelsons; Lauren = `ocd-person/a5c8c5c0-c02e-49cf-834b-f8e9d118935a` with person names `L. Nelson` and `Nelson, L.` only (no `Nelson (Lauren)` yet). All match what Part B expects.

## Part A: SD people load (only under the go)
1. Pull `/opt/ddp-open-states/people` to people `ddp/main` at or after **`71a80d5051f07b32d7f82246dc387527d4abffcc`**. Note main has moved (other PRs merged today: #70 is NOT merged and must not be, it waits for Ramon; #71 to #73 are merged and touch Massachusetts, Tennessee and Mississippi `settings.yml` / files): **the load below is South Dakota only, so those do not load.**
2. Load with the container's `/opt/venv-openstates/bin/os-people`, `--safe` first, then real, **`sd` only**. **Expected: created 0, updated 1** (Lauren Nelson's file). If it says anything else for `sd`, or any "went missing"/retirement line, **stop and report**.
3. Re-run: `SELECT name FROM opencivicdata_personname WHERE person_id = 'ocd-person/a5c8c5c0-c02e-49cf-834b-f8e9d118935a' ORDER BY name;` Expected: `L. Nelson`, `Nelson (Lauren)`, `Nelson, L.`.

## Part B: the dry run (only under the same go; after A)
Gates: no `sd` collection, load, archive or LegBot task running; `ddp:pipeline_lock:sd` empty; not Sunday from 02:00 UTC; not within 20 minutes of a nightly start. Pull `/opt/ddp-open-states` to `main` at or after **`8e8eb59b753ae925031d40e84f347fe27d35e841`**, then (host venv, `DATABASE_URL` for RDS, no `--commit`):
```
python3 relink-blank-voters.py --state sd --list <lasting path>/relink-sd-dry-rds.csv
```
Report the summary line, the CSV path and its row count. **Expected: `fill 356 / left blank 0`**, all to `ocd-person/a5c8c5c0-c02e-49cf-834b-f8e9d118935a`. **Stop, do not go on to Part C, if** fill is not 356, any row would go to another person, or it errors. The dry run writes nothing.

## Part C: not requested here
The commit (`--commit` with `--list`) needs its own go note naming "commit" and "356", after I have read the dry-run CSV.

## Not authorized
`--commit`; `vote-person-backfill` (US-only, cannot fill these); a full SD re-import or any scrape; any people load other than `sd`; any other script or restart.

Tickets: OPEN-1259 (people #74, ddp-open-states #616). Previous note: `144a88b`; your reply: `704b782`.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
