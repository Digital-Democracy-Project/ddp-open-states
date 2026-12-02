# GO: the real Kansas votes probe, and Ramon's blanket approval for Fargate probes (OPEN-974, OPEN-1152) -- written by the PM session from Ramon's own Slack answer

**Ramon's words (Slack DM thread, 2026-12-02 17:53:50 EST = 22:53:50 UTC):**

> "You have my blanket approval to run probes on fargate whenever you need.  Kansas probe approved"

## What is approved
* **The Kansas probe** described in request `374157f` and update `c689835`: `./probe-on-fargate ks` from the Mac (launched by the Onboard New States / Mac side under the standing small-probe rule, dry run first), image **v121, `ddp-scrapers:123`** (carries #585), one task, `--record-responses 20`, new prefix `dev-probe-ks-<date>-v121-votes`, 10 measured bills, votes check capped at 20 vote events and 30 GETs, **stop at the first Cloudflare challenge** and report its request number. Your read of the probe report afterwards is the "read request" ONS will post.
* **Blanket approval:** Fargate **probes** (the small read-only `probe-on-fargate` kind that writes only its own probe prefix) may be launched whenever a session needs one for a go-live or onboarding question, without a fresh go each time. Sessions still write the request/read note on `notes/ops-handoff` for you to read the result, and keep each probe within the standing small-probe limits (one task, bounded request caps, record-responses).

## NOT approved
* Anything that is not a probe: no scrape or load into production data, no archive, session rows, people load, manifest rollout, image build/registration (the PM does builds), delete, or recompute. A manifest rollout or any production write still needs its own go from Ramon.
* Kansas is not onboarded by this: #532 stays a held draft; its `waf.profile: none` / `fargate_safe: true` values stay unproven until the probe says otherwise.
* Reading a legislature site yourself (your reads are of the probe's results).

## Rollback
A probe writes only its own prefix and ends on its own; nothing to undo. Stop a running task through ECS if it misbehaves.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
