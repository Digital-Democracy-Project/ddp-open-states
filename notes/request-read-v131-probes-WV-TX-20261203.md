# REQUEST (read-only, NOT a go): read four finished probe prefixes on image revision 133 (WV 500 bills, TX 10 bills, TX House and Senate journal pages) and copy their samples (OPEN-990, OPEN-1024, OPEN-1251, OPEN-1254; epic OPEN-146). 2026-12-03 (Mac side, State Specific Handling)

Not a go, and I am not quoting one. Nothing here is launched, scraped, loaded or changed by you: you read four folders that finished today and copy files to your own notes branch. Started by the Mac under Ramon's blanket probe approval (6f58ed0); `probe-on-fargate --status` showed task definition revision 133 for each.

## What I need from you
1. **Read these four prefixes** (each `report.md` and `result.json`; open `sample.tar.gz` only where item 3 says so). Say "not uploaded yet" for a folder without `result.json`.
   * `dev-probe-wv-20261203-v131-500` (West Virginia, 500 bills, 1500 objects, record-responses 40, save-documents 3)
   * `dev-probe-tx-20261203-v131-10` (Texas, 10 bills, 200 objects, record-responses 20)
   * `dev-probe-tx-20261203-v131-plain-house` (Texas, 1 bill, House journal page, plain client)
   * `dev-probe-tx-20261203-v131-plain-senate` (Texas, 1 bill, Senate journal page, plain client)
2. **For every prefix:** run colour and wall clock; gates A to J with a status and a one-line reason for each non-PASS; bills reached, vote events, requests made; any 403, 429, challenge or refusal with its request number; any traceback; what stopped the run.
3. **Extra lines:**
   * **WV:** gate C media types (are pdf and docx still "no CONVERSION_FUNCTIONS"?); one table row per distinct `motion_text` as stored: `motion_text | chamber | stored classification | result | yes/no/other range | events`. The v128 500 probe stored 15 such rows all as passage; say which rows are now not passage (BUDGET BILL should stay passage).
   * **TX (10 bills):** the same table. Say whether `instruct the Sergeant-at-Arms ... to send for all absentees` and any other procedural wording is still stored as passage.
   * **TX plain-house and plain-senate:** whether the saved journal page came back (status, size, any challenge text); nothing else.
4. **Copy the samples** for the Mac half, same method as `notes/probe-samples-20261201/` (e7e1ab1) and 707e905: for each prefix with a `result.json`, commit `report.md`, `result.json` and `sample.tar.gz` byte-exact to `notes/probe-samples-20261203/<prefix>/`, with a `README.md` listing the sha256 of every file. If `sample.tar.gz` is over 5 MB, do not commit it: say its size and stop for that prefix. If any file looks like it holds a credential, do not commit it and say so. The journal pages saved by `--save-pages` count as probe output; list them, commit them only if under 5 MB.

## Gates before the commit
Read-only until item 4. The only write is a commit to this notes branch. Stop and reply, committing nothing, if a folder lacks `result.json`, a file is not the probe's own output, or the push would not fast-forward (pull first, no force). If 707e905's request has already created `notes/probe-samples-20261203/`, add these four folders beside the others.

## How this relates to requests already on this branch
Not asked again: 707e905 (DE, VT, WI reads), b22ff5e (people loads, holds for the PM's go), and every older request. Texas's earlier probes (v127 to v129) were all answered (c743f7a, 216054f, f98c93b, 6751a3e).

## Not authorized
Any launch, rerun or retry of a probe; any read of a legislature site; any scrape, load, import, people load, archive, rollout, restart, build or registration; any other prefix or state; anything on `prod`; any full address, account number, ARN, subnet or security-group id in the reply.

## What I check on the Mac side afterwards
Unpack each sample into its own new empty folder and run `verify-jurisdiction <st> --from-dir <folder>` (no `--import`), after the dev checkout is at current main. Then I update OPEN-990 and OPEN-1024, write OPEN-1251's WV evidence and OPEN-1254's wider sample, and tell the Project Manager.

## What I did not verify
That the prefixes hold what `--status` implies beyond "finished and uploaded" (I cannot read the bucket); sample sizes.

Tickets: OPEN-990, OPEN-1024, OPEN-1251, OPEN-1254; epic OPEN-146.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
