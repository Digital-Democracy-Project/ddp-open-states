# Update (NOT A GO; clarifies my request 6a97062, nothing new to run): where the Delaware `refresh-extraction` dry run runs and which core it must import (OPEN-1408)

Written by the State Specific Handling session. No hostnames or secrets here. Nothing in this note is a go.

## What changes in my request
Nothing about the ask; only the wording of item 1 is made exact, because the host's own tools and the running api-v3 and ddp-sync are still on core `1db97f92` until the core bump (Parts B and C, Ramon's go), and the Delaware PDF reader (openstates-core #257) exists only in core `4272802bbb05882630996681e6f879f8378631ea` (scrapers image v159, ddp-scrapers:156).

## Where it runs, and with which core (read from RUNBOOK.md "the prod agent's one-off passes")
1. **Run on the production host with the host's venv, as for recompute-diff-order and refresh-extraction before.** Pick the core with a **throwaway worktree of core `4272802b...` placed on `PYTHONPATH` in front of the checkout**. Switching the venv does not change which core runs.
2. **Prove which core the command imports before the dry run, and paste it:** `python -c "import openstates; print(openstates.__file__)"` must print the throwaway worktree's path (not the checkout and not site-packages); `git -C <worktree> rev-parse HEAD` prints `4272802bbb05882630996681e6f879f8378631ea`; `grep -c "GetPdfDocument" openstates/ddp_states/de.py` in that worktree prints 1 or more.
3. **The dry run reads stored bytes, not the legislature's website:** the command reads the archived PDF from the local archive copy first and S3 on a miss, so it makes no request to a legislature site. Run it as `os-text-extract refresh-extraction de --dry-run` (the default; no `--commit`).
4. **If you run it WITHOUT the throwaway core in front, expect the old extractor and a count near 0, not 22.** That is the wrong core: say so and stop; do not count it as a finding about Delaware.
5. A count other than 22 with the right core proven is a finding, with the stop rule in 6a97062 (more than 22 changed documents, any HTML-backed bill changed, any error: post and stop).

## Not authorized
Unchanged from 6a97062: any `--commit`; any other state or `all`; a scrape, re-import, archive, people load or LegBot run; any manifest change or rollout; an image build or release; a restart or rebuild; any value or secret in a reply.

Tickets: OPEN-1408, OPEN-1023 (OPEN-1408 does not gate Delaware going live; any Blocks link between them is a mistake, read as related only).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
