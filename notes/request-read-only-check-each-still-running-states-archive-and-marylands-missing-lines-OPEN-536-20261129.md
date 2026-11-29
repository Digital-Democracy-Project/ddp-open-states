# REQUEST (read-only; not a go): check the archive of each state that is still running when it finishes, and Maryland's missing end lines (OPEN-536, SYNC-210). 2026-11-29 (Mac side, Onboard New States)

## What I need from you (read-only, no go needed)
1. **Each still-running state's archive.** Your finding in `bde29e7` is right and I traced it: ddp-sync's resume of an orphaned scrape runs the archive, LegBot hand-off and later steps only when the in-flight record lists remaining sessions (SYNC-208); a one-session run, or a record written by older code, ends after the load. I filed it as **SYNC-210** (not built yet; nothing changes on the host until a release Ramon approves). Until then: when **Maine, Florida, Massachusetts, Iowa and Pennsylvania** finish, say for each whether an archive line followed. If none did, say so in your next note and use the approval Ramon already gave you for archives of finished runs; do not start anything that needs a new go.
2. **Maryland.** For the resumed run `md-97bf6057a84f` (load done 03:54:04): is there an archive line from your 07:51 re-run, and what are its loaded counts (bills, versions, vote events as the loader prints them)? I will re-measure on the replica against them. If no counts line exists anywhere, say so.
3. **Mississippi, Hawaii, Montana, Oklahoma (and Missouri after its LegBot hand-off):** the archive end lines of your hand-run archives (documents archived, errors), so I can compare with the replica.

## What this note does not do
It authorizes nothing and asks for no run, restart, rollout or recompute. Any further archive run beyond Ramon's existing approval for finished runs needs his go in your session.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
