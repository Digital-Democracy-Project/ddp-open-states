# REQUEST (NOT A GO, read-only): a larger South Carolina probe on the cloud scraper, to find out whether South Carolina's votes load at all (OPEN-976). 2026-11-29 (Mac side, Onboard New States)

This is a request. It is **not a go** and I am not quoting one. **Ramon decides whether to hand it over.** Nothing is loaded, nothing is archived, nothing is written to any database or to the production bucket's working tier.

## What I need from you
**Nothing now.** If Ramon hands this over, then: (1) a human on the Mac launches the probe (see "Who launches", the production host cannot start Fargate tasks); (2) you read the finished probe's `report.md` and `result.json` from the probe prefix and paste the lines in "What would settle it"; (3) nothing else.

## Why
South Carolina (go-live ticket OPEN-976) was probed on Fargate on 10-31: YELLOW, 10 bills, **0 vote events**. South Carolina has no separate votes scraper; the bills scraper reads vote pages inside each bill (`scrape_vote_history`), and the ten sampled bills were late-filed bills (S 1238 onward, dated 10/28/2026), which cannot have votes yet. So **whether any South Carolina vote reaches our data is unknown**, and a state with no votes cannot have scorecards. State Specific Handling's Mac half (OPEN-981) could not answer it from a small sample (no vote events in the sample's session).

## The probe
* **Command (the existing tool, `probe-on-fargate`, one state, no database, never a `prod` memory prefix, never Michigan):** `probe-on-fargate sc --sample-bills 400 --max-objects 3000 --prefix dev-probe-sc-<date>` on the current image (v104 or the next one; the readers merged since only change how text is read, which this probe does not exercise). Size: at 2.3 s a bill (the 10-31 sample) 400 bills is about 15 minutes; the object cap leaves room for the vote events. **It reads the session `2025-2026` (the only active one).** If the first 400 bills are again late-filed ones, the result will say so (see below) and the sample can be moved to an older session by a second run (`--session` in `verify-jurisdiction`, not exposed by `probe-on-fargate` today; not verified whether it can be set from the wrapper).
* **How many:** one task, one session, 400 bills (and their vote events, up to 3,000 objects). **Not verified:** the order in which the scraper walks South Carolina's bills (the 10-31 sample started at S 1238); a sample of 400 may or may not reach bills that have been voted on.

## What would settle it (to paste from the finished probe)
1. The sample's header line: how many bills and **how many vote events** it found (`sample: N bill(s) and M vote event(s)`), and the lowest and highest bill numbers in the sample.
2. If M is above 0: one vote event's **voter list** (count of named voters and 3 names), so we know SC's vote pages name members. If M is 0: the count of sampled bills that have passed a chamber (from their actions), which tells whether the sample could have found votes at all.
3. Any `No date found` or vote-page warning lines, and any error or block (stop and report, no retry).
**Reading the result:** M above 0 with named voters = South Carolina's votes load, scorecards are possible later; M above 0 but no names = counts only, like Alaska (OPEN-986, paused); M equal to 0 on bills that passed a chamber = a dead vote path, a fix ticket; M equal to 0 only on unpassed bills = the sample was too early, move to an older session.

## Who launches
The production host cannot start Fargate tasks (ECS is denied to it), and I do not hold the AWS keys for this: the launch is the Mac operator's one command (Ramon's step), the same as the 10-31 probes (`notes/probe-all-20261031`). I only post this request and read the report afterwards.

## Not authorized
A first scrape, a load, an archive, any write to the working tier, the database or the broker; any other state; any change to the image or the manifest; a retry of a blocked run.

## What I did not verify
That the wrapper can pass a session; how long South Carolina's site takes for 400 bills in a cloud task; that scstatehouse.gov does not rate-limit the cloud address (the 10-bill probe ran clean on 10-31); the scraper's bill order.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
