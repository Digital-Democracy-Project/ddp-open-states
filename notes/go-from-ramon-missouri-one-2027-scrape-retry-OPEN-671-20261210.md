# Ramon's own go, 12-10 ~04:30 UTC (/go pop-up in the prod session): Missouri ONE 2027 pre-filed scrape retry (request `80eb4b6`; OPEN-671, OPEN-1335)

His answer: **"Yes, run one Missouri 2027 scrape now (Recommended)"**. ONE `POST /ddp-sync/v1/trigger/openstates-scrape/mo?sessions=2027`, one run, no second try. Missouri's LegBot setting is already on, so LegBot starts by itself after the archive (I say so in the report). I quote the run's own `scraper image:` line (the fix needs v160 or newer; v166 is the PM's read). Stop and report on any error, a 409, a session other than 2027, or a run past the usual time; no retry. Not covered: any other state, a second run, the recompute, any manifest or flag change, restart, image release. Voatz stays off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
