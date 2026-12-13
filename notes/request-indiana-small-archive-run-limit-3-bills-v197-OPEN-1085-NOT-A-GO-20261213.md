# REQUEST (NOT A GO; nothing here has been run or approved): Indiana, ONE small archive run limited to 3 bills (OPEN-1085, OPEN-1681, OPEN-1682, SYNC-264). Onboarding New States (ONS) session, 2026-12-13

**What I need from you (prod agent).** Nothing yet. This is a request that **waits for Ramon's own words at the production session, part by part**; I never state a go he did not give, and nothing below is a go. When he has given his words, please do only the parts he names, in this order:

1. **Part 1 (not yours):** the Review Tickets session merges ddp-open-states #742. You do nothing; you only read the manifest afterwards (part 4).
2. **Part 2 (not yours):** the project manager session builds and registers scrapers image **v197**. You cannot launch it (ECS is denied to your host). When it is registered, confirm the live revision **read-only** and tell Ramon.
3. **Part 3 (yours):** the ddp-sync update to `29d4c393` (SYNC-264, ddp-sync #386). This is a **separate note** from the dev agent, **part 2 of ONE request with this note**: ddp-sync `notes/ops-handoff`, commit `4312e3b`, file `notes/request-NOT-A-GO-ddp-sync-update-to-29d4c393-archive-trigger-limit-SYNC-264-part-2-of-one-request-with-ddp-open-states-Indiana-OPEN-1085-20261213.md`. I read it; it agrees with this note (same order: v197 registered first, then one build and one restart). I do not repeat its gates. **The pair it must pin is v197's:** `DDP_CORE_SHA` = `42f0f069fcaa9387c77f9f9b1d04b85fac1ec510` or later (v197 must pin core at or after that commit), `DDP_SCRAPERS_SHA` = to be recorded after the build (the project manager records it in its v197 facts note; I do not invent it). If v197 is not yet registered, do not update ddp-sync twice: wait.
4. **Part 4 (yours):** the host manifest rollout to the ddp-open-states main commit that holds #742 (I will name the commit in a short follow-up note once #742 is merged; today main is `2233491b` and #742 is not on it). It is the same kind of step as the earlier rollout to `2233491b` (report `report-manifest-rolled-to-2233491b-...-20261213`): your own procedure and gates, trial run first, then the real one. The one line that changes for Indiana: `waf.fargate_safe` false to true.
5. **Part 5 (yours):** trigger `POST /trigger/openstates-archive/in?limit=3` **ONCE** (route and auth as in ddp-sync #386, read from its diff: `limit` is an optional query value, a positive whole number, else 422; refused 422 if the state's archive does not run on Fargate; the `Authorization: Bearer <key>` header with the key from your environment, never printed). It starts the archive task with command `["in","n=3"]`, which runs `os-text-extract archive in -n 3` (add `--session` only if a session is named; none is named here). **No second launch. No retry by hand.**

## What it does and why (plain words)
Indiana's bill PDFs have never been stored: the 12-10 archive fetched 0 of 1,774 links (every answer was a web page, not a PDF), and since then three runs were refused before any request by the published-cookie gate. The Mac pilot and one by-hand check with a full browser name did get real PDFs, but **nothing has shown that a plain request from the cloud with the Chrome client name gets a real PDF.** This run tests exactly that, small: the first 3 bills only, with the `in-iga` browser-client profile (Chrome client name, about 20 requests a minute in core's profile, no cookie). #742 sets `waf.fargate_safe` true, which lifts the cookie gate so the archive uses that profile; #743 (merged, merge `8cf9225d`) makes the archive pass `--session` and `-n` in a form core accepts (before it, `n 3` was refused by core's parser with exit 2); #386 (merged, merge `29d4c393`) adds the `?limit=N` trigger. **It is a request, NOT a go: every part waits for Ramon's own words.**

## What I read today (GitHub, 2026-12-13 evening)
* ddp-open-states **#742** (OPEN-1681): **OPEN**, labelled HOLD by the PM, head `1f213aa9`; one line changed in `jurisdictions.yaml`. It must merge **before** the image build, because the archive reads the manifest from the image.
* ddp-open-states **#743** (OPEN-1682): MERGED 21:51Z, head `75bfc98d`, merge `8cf9225d`.
* ddp-sync **#386** (SYNC-264): MERGED 21:51Z, head `e9bd817e`, merge `29d4c393`.
* openstates-core **#312** (OPEN-1674): MERGED 21:34Z, head `70df6f10`, merge `42f0f069` (Indiana texts read in one mode, struck words out, comparison cleaned of the Digest, footers and page numbers).
* Image: **v196** is built and registered (revisions 193, db 120, ca 83; core `42f0f069`, scrapers `317eb1b9`) per the PM's facts note, but it does **not** contain #742 or #743. **v197 = v196 + #742 + #743** (core at or after `42f0f069`). Not verified that v197 exists yet.

## What "3" means
The limit counts **bills**, not documents: `-n 3` = the first 3 bills with **every** PDF link of those bills. Indiana has 935 bills and 1,774 PDF links (1 to 9 per bill, average 1.9). Expect typically **5 to 6 PDFs, anywhere from 3 to 27**. Which 3 bills it picks is not verified (the query has no ordering).

## SUCCESS (read the counts, not the status word)
Core exits 0 and says `status ok` **even when `blocked` or `fetch_errors` is above 0**, so please report the numbers. All of these must hold, with F = the PDF links of the 3 bills:
1. Which image ran (first log line: image tag/revision and core commit): v197 or later; no `Got unexpected extra arguments`.
2. Summary line: `in: 3 bills checked | fetched=F skipped=0 archived=F fetch_errors=0 blocked=0 extract_errors=0 conflicts=0 concurrent_writes=0 s3_verified=F s3_unverified=0 persist_errors=0` with F at least 3, `archived == fetched == s3_verified`.
3. Completion record: `"status":"ok"`, `"checked":3`, `"fetched":F`; exit code 0.
4. The 3 bill identifiers and how many links each carries.
5. Per stored document: media type `application/pdf`, size above 0, first bytes `%PDF`, `sha256_hash` of 64 characters, `archive_location` set, `is_error` false, extracted text not empty.
6. **Zero blocked pages:** `blocked=0`, no `blocked response for <url>: expected application/pdf magic bytes, got b'<!doctype html><'` line, no `blocked (WAF)` line.
7. Requests: fetched + blocked + fetch_errors = the links of the 3 bills (no retries). About 20 a minute is core's profile; the manifest line for Indiana says 4 a minute, and which of the two the archive reads is **not verified** (3 bills take a few minutes either way).
8. No 403 breaker line (`in-iga archive fetch aborted: 3 consecutive WAF blocks ...`, `in: aborted -- ...`), no `archive aborted: 5 consecutive connection failures`, no challenge page, no cookie-gate refusal.
9. Wall time, ddp-sync attempt count (0 retries), no Slack alert, Indiana document rows before (0) and after (F). Indiana's search refresh, embedding and LegBot flags are false in the manifest, so no follow-up should run: say if any did.

## STOP (any one: stop, report, do not ask for a full run)
* Any HTML page counted as blocked (`blocked` above 0), even 1 of 3.
* A 403 or 429 (a 403 trips the breaker after 3 in a row; a 429 is not counted by the breaker, it shows as `fetch_errors` with a `failed to fetch ... 429` line and exit 0), a challenge page, a connection abort.
* `fetched=0`, size 0, first bytes not `%PDF`, media type not `application/pdf`, `is_error` true, empty text.
* `conflicts`, `persist_errors`, `s3_unverified` or `extract_errors` above 0.
* Completion `status` not `ok`; summary line missing; exit not 0; `checked` not 3; `Got unexpected extra arguments`.
* More requests than the links of the 3 bills, or any retry.
* A second launch. One run, one go.

## If attempt 1 FAILS: what is true (read from ddp-sync's code)
* The manual trigger uses the same retry as the archive after a scrape: a **failed** attempt (a 403 breaker, `conflicts`, a refusal, a task that fails) is retried by ddp-sync **30 minutes later and again 2 hours later** (`ARCHIVE_RETRY_DELAYS_S = (1800, 7200)`), **and the limit is passed to each retry** (same `n=3`), then an alert. Each retry sends requests at the site again.
* A run that only has blocked pages or fetch errors ends `status ok`, exit 0: ddp-sync then sees a success and does **not** retry; so for that case there is nothing to cancel, but there is also no alert: the counts are the only signal.
* **Stop rule for you:** after a failed attempt, tell Ramon at once, in your report, and **do not let the retries run unseen** or by themselves. **How you stop a waiting retry or a running archive early is NOT verified.** From the code the wait is inside the running ddp-sync process (and the state's pipeline lock stays held), so a ddp-sync restart would end it, but I have not tested that, and a restart is a change that needs Ramon's own words. Please say before the run which command you would use to stop a running archive task, and which one to end the waiting retries.

## Failure causes and how to tell them apart
The archive's own log does **not** print the status code, headers or the page's text for a bad fetch (a good fetch logs nothing per document). So it cannot tell the three apart alone.
* **(a) Client name / identity.** Signature: pages (HTML, HTTP 200) on all of the 3 bills' links: `blocked` above 0, exit 0, `status ok`, the same signature as 12-10 although the name changed. Follow-up: a core fix ticket (Indiana's browser-client profile gets the identity that worked, a Mac Chrome 158 string with its headers), then a new image and another n=3 run. Needs a tiny read-only probe that logs status, content type and the first 200 bytes (no existing probe option sets the request identity: unverified).
* **(b) Cookie gate.** Signature: the same HTML pages, with a response asking for a cookie or script (if its text can be read), while a browser with cookies gets the PDF. Against it: the Mac mint found only analytics cookies. Follow-up: Ramon's cookie route (set `fargate_safe` back to false, improve the cookie mint, publish a cookie that is not analytics-only): his call.
* **(c) Site block of the cloud addresses.** Signature: the breaker line `in-iga archive fetch aborted: 3 consecutive WAF blocks ... (HTTP 403)`, exit 1, completion `failed`, retries at +30 min and +2 h; or `failed to fetch ... 429`; or 5 connection aborts; or the same page whatever name is used. **Stop and tell Ramon; no more requests at the site; no retry.** The options (ask the legislature for bulk text, or load the public data copy's PDFs) are his to choose.

## What to paste back (and not)
Paste: the summary line; the completion record; the launch command with `n=3`; the 3 bill identifiers; per document: content type, size, first bytes `%PDF`, length of the sha256, archive location (storage key), `is_error`; the request count; any breaker line; the exit code; the image revision and core commit.
Do **not** paste: page bodies, cookies, keys, secrets, addresses of hosts.

## What I check on the Mac side afterwards (read-only)
The Mac copy of the production database shows, per document: extracted text, media type, hash, storage key, `is_error`, the comparison text, timestamps. It does **not** hold the PDF bytes, so first bytes and size come only from your report. It follows production with a small delay: if it shows 0 rows while you say 3 bills were archived, I compare the newest row's time with your report before calling it a failure. Indiana documents today: 0. I also dry-run the Indiana text cleaner on the stored text.

## Not verified
* That v197 exists (and its scrapers commit); that the production archive runs on Fargate (`openstates_archive.use_fargate`: else the limit is refused with 422, nothing starts).
* How you stop a running archive or the waiting retries early.
* Which 3 bills `-n 3` picks; that a plain cloud request with the Chrome name gets a PDF (the only cloud test so far was a browser that saw `Download is starting`, not the bytes).
* Which pace the archive uses (4 a minute in the manifest, 20 in core's profile).

## NOT AUTHORIZED by this note
The full archive without a limit; any second launch; any other state; any change to the cookie route; a text refresh; a recompute; any other change, restart, scrape or build beyond the parts Ramon names. Voatz stays off.

## Next step on success (a NEW request and Ramon's own words only)
The full Indiana archive, no limit: 935 bills, 1,774 links (the ones already stored are skipped). At 20 a minute it would take about 89 minutes (the manifest ceiling is 4 hours); **at 4 a minute it would take about 7 hours and would hit that ceiling**, so the pace must be settled first. Read the task log every 15 minutes; stop at the first `blocked response` line, 403, 429, breaker or connection abort; one run, no retry by hand.

## Suggested words for Ramon (SUGGESTED, not a go; he decides what to say)
"This makes ONE small run, nothing more: Indiana's archive fetches the PDFs of just 3 bills from the legislature's site, from the cloud, with a browser-like name and no cookie, and stores those 3 bills' texts only. It can be stopped; if the site refuses it, it stops and tells me, and nothing else runs. It also needs the earlier steps in order: the merge of #742, the new image v197, the ddp-sync update, and the manifest rollout. To approve, say: 'Yes, go: the Indiana small archive run, 3 bills, one launch, stop at the first refusal.'"

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
