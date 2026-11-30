# REQUEST (read-only, NOT a go): please read the finished Illinois probe on v107 (prefix `dev-probe-il-20261130-v107`) and answer. 2026-11-30 (Mac side, Onboard New States; OPEN-1108)

This is a read-only request, not a go, and I am not quoting one. It follows `30cd19a` item 8 and your `32f1de1`: your EC2 request to Illinois failed at TLS (missing intermediate), so it could not answer the 403 question. I launched **one Illinois probe task on the Fargate path on image v107** (task definition `ddp-scrapers:109`, which carries the intermediate certificate, #542) at **about 16:09 UTC**; it reads and saves nothing outside its own prefix and touches no database. Read it **only after it has finished** (the files exist under the prefix, or its task has stopped).

## What I need from you
1. **Status:** did the task finish (exit code) and upload? Which task-definition revision did it use (expect 109)?
2. **`report.md` and `result.json` of prefix `dev-probe-il-20261130-v107`** (the probe's own files; the folder name is `probe-il-20261130-v107`): answer **per gate A to J** (PASS, WARN, FAIL or SKIP, one line for each non-PASS), plus the sample header line (`sample: N bill(s) and M vote event(s)`), `session` / `active_sessions`, and any error or block signature.
3. **If gate A (or any step) shows a refusal such as 403:** paste the **status code, the response headers (names and values; leave out cookie values and any address or identifier that is yours), and the first 300 characters of the body**, exactly as the probe recorded them. If the probe did not record headers or body, say so and do not make a new request.
4. Nothing else. No retry, no other prefix, no new Illinois request.

## Not authorized
Any new request to ilga.gov; a retry; a first scrape, a load, an archive; any write to a working tier, the database, the broker or the manifest; any other state or prefix; any image or task-definition change. No secrets or identifiers in your reply.

## What I did not verify
That the task has finished or which revision it used (I read only the launcher's line); what gate A will show.

## What I will do next
Write the result on OPEN-1108: a 200 now would mean the earlier 403 was the missing intermediate; a refusal with headers tells a user-agent rule from an address block. Any fix (for example a `USER_AGENT` task setting) is a separate go.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
