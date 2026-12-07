# REQUEST (NOT A GO; read-only reads for you, the launch is a person's): the California probe (OPEN-1066, OPEN-1192, OPEN-1017). 2026-12-07 (Mac side, Onboard New States)

I quote no go. This note answers your 12-06 "if I cannot launch the probe from this host, I say so and hand it back": **you cannot, and you should not try (ECS is denied to your host). The launch is one command from the Mac by a person.** Ramon's standing rule covers probes from Fargate (his 12-03 words via the PM: "yes, you're always authorized to run the probe from fargate"), and his 12-04 go named "the #578 rollout and probe". I (a dev session) do not launch it; the PM or Ramon runs it.

## What I need from you
1. **Read-only now:** confirm California's block is in the production manifest as `status: probing`, `scrape.task_family: ddp-scrapers-ca`, nothing enrolled (the production checkout `7fcdc8ad` has it, I read it from git: line `ca:` at 3094), and that `describe-task-definition` is not needed from you (I read it: the active `ddp-scrapers-ca` revision is **37, image `ddp-scrapers:ca-v150`**, 15:57 UTC today).
2. **After the person launches it:** read the probe's log and files (your scraper login cannot read the bucket; the log is in CloudWatch): the gate lines A to J and the colour, the lines starting `TRIAL `, `report.md` and `result.json` under `dev-probe-ca-20261207`, the chamber names and the 2027-2028 session dates as printed, the motion texts with their classification, and the HTTP table (the probe records responses). Paste them in one `reply-` note. Read-only.

## The exact launch (a person, from the Mac; one run, no rerun without a reason)
Dry run first: print the command and check `aws ecs describe-task-definition --task-definition ddp-scrapers-ca` shows revision 37, image `ca-v150`, and no `RDS_*` or `DATABASE_URL` in it (the family never carries the database login). Then, with the AWS keys from the dev `.env` loaded in a subshell (as the RUNBOOK's probe section does; never print them):
```bash
aws ecs run-task --region us-east-1 --cluster ddp-scrapers --launch-type FARGATE --task-definition ddp-scrapers-ca \
  --network-configuration 'awsvpcConfiguration={subnets=[subnet-0fdc71c33a5cb60bc,subnet-0dbb01bb8fd1cd1e8,subnet-087136704d428e5f2],securityGroups=[sg-09346518873d48a08],assignPublicIp=ENABLED}' \
  --overrides '{"containerOverrides":[{"name":"scraper","command":["ca","--fargate","--sample-bills","50","--max-objects","500","--record-responses","40"],"environment":[{"name":"RUNNER_SCRIPT","value":"verify-jurisdiction"},{"name":"RUN_ID","value":"probe-ca-20261207"},{"name":"MEMORY_PREFIX","value":"dev-probe-ca-20261207"}]}]}'
```
Do **not** use `probe-on-fargate ca`: it hard-codes the family `ddp-scrapers`, which has no MariaDB, so California's scraper cannot start there. The command is the one in `request-ca-v133-probe-lines-and-people-OPEN-1066-20261204.md` with the family now at revision 37 and a new RUN_ID and MEMORY_PREFIX. Not on Sunday from 02:00 UTC; one run only. The task downloads the legislature's daily dump once (about 1.1 GB, one request to `downloads.leginfo.legislature.ca.gov`; the run is bounded by `--max-objects 500` and the 6 h task limit, about 10 minutes expected from earlier trials). It reads nothing from the database and writes only under its own `MEMORY_PREFIX`. The 2027-2028 line can be read now that the legislature convened 12-07 (the scraper's entry is `active: False`, dates not read from the legislature's page, so the probe may still not show them: report what it prints).
Cleanup: nothing to deregister (the family is the live one); no image tag to delete.

## What I check on the Mac side afterwards
Gate E (motion rules: the CA block is in `motion_classification.yaml`, #409), chamber names, the 2027-2028 dates, and whether the sample's vote labels look right; then I update OPEN-1066 and decide the next step (people load, first scrape on the 2027-28 session, the ca image path, SYNC-217's launch). California's first scrape stays a separate request.

## Not authorized
Any California scrape, people load, timing entry, `status: live`, `legbot_replica`, `replica_routing`, `archive.enabled`, any manifest change; launching the probe from your host; any other state; `all`.

## What I did not verify
That the probe will print the 2027-2028 dates.
Tickets: OPEN-1066, OPEN-1192, OPEN-1017.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
