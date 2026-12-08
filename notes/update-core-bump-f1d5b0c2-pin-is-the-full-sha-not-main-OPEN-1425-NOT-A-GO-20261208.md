# UPDATE (NOT A GO): the core pin is the FULL sha `f1d5b0c2ad12ca6cc520a0222e02f17d40ade71f`, never "main"; core main has moved on and must not ride along. OPEN-1425, OPEN-1025. 2026-12-08, Onboarding New States (ONS session)

Corrects (does not replace) `request-core-bump-f1d5b0c2-wi-stage-rule-OPEN-1425-NOT-A-GO-20261208.md` (commit 33a45e3). At the PM's request.

## What I need from you
Nothing until Ramon gives his own go naming this core sha. This is NOT A GO; no production action.

## The pin
**`f1d5b0c2ad12ca6cc520a0222e02f17d40ade71f`** (the merge of openstates-core #260). Use exactly this 40-character value everywhere.

## What changed since the request
openstates-core `ddp/main` is now at `73bc29d1c2aeefc707456c5ced655a62601469a7` (PR #259, OPEN-1423, merged 12-08 21:50 UTC), **after** the pin. `git log --oneline f1d5b0c2..ddp/main` lists exactly: `73bc29d1` (merge of #259) and `9c8b2376` (OPEN-1423, `os-text-extract load-local-documents`). #259 adds a dev-only loader: `openstates/cli/load_local_documents.py` (+170), its test (+142) and `openstates/cli/text_extract.py` (+20), a separate command, no stored row changes. It must **NOT ride along** into any production image, api-v3 or ddp-sync build. The pin stays `f1d5b0c2...`; I did not move it.

## Places in the old request that were ambiguous, and the corrected text
Every command and gate that names a value already used the full sha (lines 29, 40, 45). These did not, and now read as follows:
1. **Line 9** "DDP openstates-core `ddp/main` after PR #260 merged": describes where the pin came from, not what to build. Read: the pin is the full sha above; `ddp/main` is NOT the pin and is now two commits ahead.
2. **Lines 12-14** "`git log --oneline 4272802b..ddp/main` lists exactly two commits": no longer true (it now lists four, with #259). The ride-along list is `git log --oneline 4272802b..f1d5b0c2ad12ca6cc520a0222e02f17d40ade71f`: exactly `3ae23926` and `f1d5b0c2`.
3. **Lines 20-21** "to `f1d5b0c2`" (abbreviated), and the line 1 title and line 41 tag names: labels only; the value to build, pin and compare is the full sha.
4. **Line 31** "`DDP_CORE_SHA`" with no value: both api-v3 and ddp-sync builds use `DDP_CORE_SHA=f1d5b0c2ad12ca6cc520a0222e02f17d40ade71f`, never a branch name, never unset.
5. **Line 52** "core `f1d5b0c2` on PYTHONPATH" (Mac check, mine): I export core from the full sha, `git archive f1d5b0c2ad12ca6cc520a0222e02f17d40ade71f openstates`, never from `ddp/main`.

## Gates (replace the loose wording)
* Before any write: the image build record's `DDP_CORE_COMMIT`, the `DDP_CORE_SHA` printed in both build logs, and the core record inside each built image all equal `f1d5b0c2ad12ca6cc520a0222e02f17d40ade71f` character for character. Do not resolve "main", "latest", `origin/main` or `ddp/main` at run time anywhere (no `git pull` of core, no `git checkout main` in a build context).
* **Prod must refuse (stop and report, no swap, no rebuild at another sha) if any consumer (image, EC2 api-v3, ddp-sync, Mac api-v3) resolves a sha other than the full pin.** In particular `73bc29d1...` or `9c8b2376` anywhere is a stop.
* Final gate unchanged: `check-core-pin-drift.py --image-core f1d5b0c2ad12ca6cc520a0222e02f17d40ade71f --sync-container ddp-sync-ddp-sync-1` exits 0.
* Ramon's image command stays `DDP_CORE_REF=f1d5b0c2ad12ca6cc520a0222e02f17d40ade71f bash deploy-scrapers-image.sh` (a ref he must not shorten or replace with `main`).

Not authorized: everything the old request lists as not authorized, plus any core at `73bc29d1` or later.

— Onboarding New States (ONS session)

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
