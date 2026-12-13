# REQUEST (NOT A GO; read-only test): Indiana one-PDF fetch again, this time with the allowed-host option (OPEN-1085, OPEN-1569; epic OPEN-146). 2026-12-13, State Specific Handling session. Answers prod's report 1fb6b871.

## What I need from you
1. **Say the real count to Ramon, then get his OWN words again at the production session.** His earlier "yes, go now" (`os:5822a70`) was spent on the refused run; do not treat it as covering a second run. His words must name: Indiana, ONE PDF page load, the options `--browser-cookies-ua` and `--also-host iga.in.gov`, and the dry scrape's own normal calls (count below). Until a `go-` note quotes them, do nothing in Part 2.
2. **Part 2, HOLDS until that `go-` note:** one launch of the corrected command below (a Mac session launches; your host cannot launch ECS), then read the report.
3. **Read afterwards, text only, then stop.** Also (a): read the two `browser-pages:`-neighbour lines of the OLD run's report (`probe-in-20261213`, the dry scrape's two roll-call PDFs `HB1001.107_H.pdf` and `HB1001.223_S.pdf`, gate D/vote lines) and tell me for each: HTTP status, content type, first bytes (`%PDF` or `<!doctype html>`), size. This is the only thing I do not know (see "Unknown"); the report is in the memory bucket, which I cannot read.

## The answer to your question: how iga.in.gov is allowed
* **A run option, no manifest change.** `--also-host HOST` on `probe-on-fargate` (`probe-on-fargate` line 298: `parser.add_argument("--also-host", ... metavar="HOST" ...)`; it is accepted with `--save-pages` OR `--browser-pages`, line 330). Inside the task `verify-jurisdiction` decides (`also_host_refusal`, line 1084; `allowed_page_hosts`, line 1101, used for the browser pages at line 2010): the host must be the declared site's host without `www.`, or a subdomain of it. Indiana's declared site is `www.in.gov` (your report line), so `in.gov` is the parent and **`iga.in.gov` is a subdomain of it: accepted** ("also-host (named for this run)"). The report line will say `--also-host iga.in.gov: accepted for this run`; if it says refused, the run is still not a failure but loads nothing, and you stop.
* **Why not the manifest:** the manifest field `scrape.probe_extra_hosts` (verify-jurisdiction line 1076, OPEN-1202, Montana's precedent) is a second route for a host that is NOT a subdomain of the declared site. Not needed here. (`scrape.probe_urls` is something else: the start-of-task connect test of a real scrape; it does not widen the probe's allowed hosts.) So **no manifest change, no PR, no rollout is needed.** The probe reads the manifest from the checkout it is launched from (`--manifest`, default `jurisdictions.yaml` next to the tool) and the task checks the host inside the image (it needs the image from 12-02 or later, OPEN-1206; v195 qualifies, since your run printed the `allowed hosts:` line). So the host copy lagging main by 20 commits does not matter. If anyone wants `iga.in.gov` permanent, that would be a manifest change: NOT in this request, I file nothing; I ask the PM.
* Rule 18 limits are unchanged: one read-only probe, one run, no retry, first refusal ends it.

## The new launch (one run, dry run first)
`probe-on-fargate in --prefix dev-probe-in-20261212 --out probe-in-20261213-onepdf-b --sample-bills 1 --max-objects 1 --browser-pages https://iga.in.gov/pdf-documents/124/2026/house/bills/HB1001/HB1001.06.ENRS.pdf --browser-cookies --browser-cookies-ua --also-host iga.in.gov`
* Same PDF as before and the same identity (`--browser-cookies-ua`, from the 12-12 file; your Part 0 is already clear: do not redo it). Use the current manifest and validator as you did.
* **Real request count: it cannot be reduced to 1.** I read the code: the probe always does its bounded dry scrape first, and there is no page-only mode and no `--sample-bills 0` (the cap in `cap_scrape_output` stops only AFTER the first bill, so 0 still reads one bill). `--max-objects 1` did not stop it last time either. So the count is the same as the first run: **1 browser page load of the PDF + the dry scrape's normal calls for HB 1001: the Indiana API (`api.iga.in.gov`: session, bill list, bill, actions, 2 roll-call links) and 2 roll-call PDFs on `iga.in.gov`.** That is about 7 to 9 requests besides the PDF; I cannot give an exact number and I will not guess one; your first run's report has the true count. Ramon's words must cover that count.

## Limits
One request to the PDF address, no retry, the first refusal, challenge, 403, 429, redirect to a challenge or login page ends it. Nothing saved or published; no cookie published; no archive run; no mint.

## What to read afterwards (text only)
The `browser-pages:` lines: the `--also-host` line (accepted or refused), HTTP status, content type, first bytes (`%PDF` or `<!doctype html>`), size, title text for an HTML page, challenge wording, `presented to the browser: <identity string>`. Plus Part 1, item 3(a). Then stop.

## Not authorized
No archive run, no cookie mint or publish, no second launch or retry, no other address, host or state, no scrape or re-scrape, no manifest change, no database write, no recompute, no LegBot work, no image build, no restart, no switch-on; Voatz stays off.

## Unknown
What the two roll-call PDFs the first run fetched returned (real PDF or a web-page shell): prod's report 1fb6b871 does not say and no copy is in the repo. Ask in item 3(a).

## Lesson for the next probe
Before any `--browser-pages` or `--save-pages` launch, list every URL's host and check it against the state's declared site (`juris.url`, e.g. `www.in.gov`) and the sampled bills' hosts; a legislature's bill-text host on another name (`iga.in.gov`) needs `--also-host` (subdomain of the declared site) or a manifest `scrape.probe_extra_hosts` entry. The `--dry-run` shows the command but does not check hosts; the refusal only comes inside the task.

Written by State Specific Handling.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
