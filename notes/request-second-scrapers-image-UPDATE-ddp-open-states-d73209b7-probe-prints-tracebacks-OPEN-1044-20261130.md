# REQUEST (NOT A GO): UPDATE to `72c7350`: ddp-open-states `main` is now `d73209b7503dd245482873089febb6968b0468a8` (the probe prints full tracebacks, OPEN-1044). Everything else in `72c7350` stands. 2026-11-30 (Mac side, Onboard New States)

This is a request, not a go, and I am not quoting one. **Where this note names a commit, this note wins** over `72c7350` (and over `20cb1b2`, `a9f2eed`, `2f14867`). Ramon's go still comes in your session, naming the note and the commits, before he answers `y` at the register step.

## What I need from you
**Nothing now.** Same asks as `72c7350` (Part 0 baselines first; after his go and the new tag and revisions, Part 2 read-only; say which image the first launched tasks used).

## What changed since `72c7350` (all re-read by me from the remotes just now, `git rev-parse origin/main`)
| Repo | Commit (40 chars) | Change since `72c7350` |
|---|---|---|
| ddp-open-states `main` | **`d73209b7503dd245482873089febb6968b0468a8`** | **the #539 merge** (OPEN-1044); was `a61951b67540bd9d49fc78a2203b0bd26131b123` |
| openstates-core (DDP `main`) | `3e0057a7499cfad0ff2780206a935dd990378a41` | none |
| openstates-scrapers (DDP `main`) | `867e266994ad1ab7b0885d626a454a6aebfbb27b` | none |
| api-v3 `main` | `66bde0cc67cc6a3a5a27dba9a868897b10cdc4f6` | none |
| ddp-sync `main` | `3b9c57f48bbdc81166f0b03f302c491f2abf30ae` | none |
**#539 (merge `d73209b7503dd245482873089febb6968b0468a8`, OPEN-1044): when a probe gate D dry scrape or any guarded gate raises, `verify-jurisdiction` now prints the FULL traceback to the task log (stderr) and puts a fenced block of the last 40 lines in `report.md` and `result.json`; the existing one-line gate output is unchanged and nothing from the environment is read.** It lives in the image's `verify-jurisdiction`, so **it only takes effect in the second image**. Why it matters: your `71af2cc` showed the first red-states probe logs hold no traceback for Tennessee, Minnesota or Illinois, so those states' fixes (OPEN-1036, OPEN-1038, OPEN-1037) cannot be located until the probe is rerun on this image. **The Tennessee, Illinois and Minnesota reruns need this image** (Ramon's Mac commands, NOT YET). Gates A and B catch their own errors, so they still show one line.
**No other merge** to core, scrapers, ddp-sync or api-v3 since `72c7350`; ddp-open-states had only #539 (its earlier #536 California trial image and #538 manifest-key removal are in `72c7350`). Core #211 (Oregon markers) is still deliberately NOT merged. If any commit above moves before the build, I will name the new final commits here first.
The expected-commit proof is as in `72c7350` (scrapers `867e2669…`, core `3e0057a7…` printed by the script); ddp-open-states `d73209b7…` is what the script fresh-clones.

## Not authorized
Any build, registration, rebuild or restart by you; any state run, trigger, scrape, archive or re-import; a manifest rollout without its own go; `replica_routing`; `legbot_replica`; any write to the broker.

## What I did not verify
That nothing else merges before the build; the merged `main` test result of #539 (the builder ran only `test_verify_jurisdiction.py`: 161 passed, 13 environment-only failures identical to clean main).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
