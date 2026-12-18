# REQUEST (NOT A GO): launch the New Hampshire bill-text insert TRIAL from the production host (it saves nothing)
PM session, 2026-12-18 about 18:35Z. **This is a request, not a go: Ramon takes it to the production agent and gives (or withholds) his own words in that session.**

**Why the production host:** Ramon's words in the PM session (this date): *"if the AWS IAM profile that you have on /ddp-open-states/.env doesn't have permission to do this, then there's no command i can run here that will do it either. that means you would need to ask the prod agent to run it from EC2"*. The scraper login was refused twice (`ecs:RunTask` on the `ddp-scrapers-db` family: no identity-based policy allows it). Earlier (12-18 about 17:20Z) Ramon approved the trial itself (his answer in the PM session: "Yes: I launch the trial after the image exists (Recommended)"): the image exists (v224 = `ddp-scrapers-db:148`, recorded in `712d7114`).

## What is asked (one Fargate task; read-only database session; nothing saved)
Run ONE task of the `ddp-scrapers-db` family at revision 148 (or the newest active revision at or above 148; it must carry the NH insert tool and its one-off runner: `/app/insert-nh-docket-versions.py`, `/app/nh-insert-task.py`), cluster `ddp-scrapers`, region us-east-1, Fargate, the same network settings as ddp-sync's `cloud_path.fargate`, with this container override (container name `scraper`):
```
{"containerOverrides": [{"name": "scraper",
  "environment": [{"name": "RUNNER_SCRIPT", "value": "nh-insert-task.py"}],
  "command": ["dev-probe-nh232-part00-20261217,dev-probe-nh232-part01-20261217,dev-probe-nh232-part02-20261217,dev-probe-nh232-part03-20261217",
              "--state", "NH", "--session", "2026", "--mode", "versions"]}]}
```
Use a fresh client token (e.g. the first 40 hex of sha256 of "nh-insert-trial-20261218"). **No `--commit`, no `--bump-updated-at`, no `--list`, no `--max-bills`.** The runner fetches the four saved page folders (the 232 pages from the 12-17 probes) from the scraper-memory bucket and adds `--pages` and `--scrapers /opt/openstates-scrapers` itself.

## Read back (counts only, in a status note)
The task's exit code; the closing lines of its log; the database name it connected to (**it must NOT be production's name for a write path: this trial opens a read-only session; quote only the database name**); pages read (expect 232); the bills it WOULD insert versions for (the rehearsal expects 232 bills with no text), rows it would insert, and any refusal or ERROR line verbatim (counts and the refusal words, no personal data).

## Stop rules
Stop and report (no retry) on: any refusal or ERROR; an exit code other than 0; a page count other than 232; a database name that is not the one you expect; the fetch saying `sample.tar.gz: unknown` (nothing ran: tell me and I will check the bucket folder names). The trial saves nothing; the later real run (`--commit`) is a separate request and a separate go from Ramon. Voatz off; no emails.
