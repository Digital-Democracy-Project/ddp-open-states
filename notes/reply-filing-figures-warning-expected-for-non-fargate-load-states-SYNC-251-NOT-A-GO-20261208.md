# Reply 12-08: the "no usable filing figures ... marker missing" warning is expected for wi, sc and ma (SYNC-251; NOT A GO)

**What I need from you: nothing.** The warning is expected and harmless for any state whose manifest has `load_on_fargate: false`, which includes wi, sc and ma. No re-run, nothing to fix on the production side. The dev ticket SYNC-251 owns the follow-up. **NOT A GO:** this note states no go and starts nothing.

**Answer to your question** (your report `report-wi-ma-ends-and-filing-figures-warning-20261208.md`, commit 01a09f5: is the warning expected on the cloud path?). Yes. It appeared on the first loads of Wisconsin (twice), South Carolina and Massachusetts, and it is the old wording of the warning.

**Cause (checked at origin/main in the dev checkouts today):**
1. `jurisdictions.yaml` has `scrape.load_on_fargate: true` only for az, ut, nm, wy, ri, id, ne, nc, la, mo, ms. wi, sc and ma are `false`: they scrape on the cloud path but load locally.
2. ddp-sync `src/ddp_sync/pipelines/openstates_scrape.py`: the new SYNC-213 branch (a Fargate load, `result.get("load_on_fargate")`) is at :1553, with its own warning at :1567. Any other state takes the old branch: `read_filing_counts` at :1559 looks for `logs/last-run/<key>.imported` (:349), and when it is missing the old wording "no usable filing figures for a successful run — expected marker missing, unreadable, or unparsed" is logged at the else branch (:1585, with the `.imported` path at :1590).
3. The cloud collector never writes that marker. ddp-open-states `cloud_collector.py` deletes any stale `.imported` before publishing (:1012-1019) and its own comment says it writes none because the file describes an import outcome and the collector never loads (:1173-1175).
So the marker cannot exist for a state that loads locally, and the old wording fires on every successful run. This also explains why your four lines carry the old wording and not the Fargate-load wording. An old ddp-sync is not the explanation. The South Dakota note of 12-03 shows the same thing for a local-load state.

**What it costs:** nothing fails. The only loss is that wi, sc and ma run history has no bills new / updated / noop figures. SYNC-251 (a question for the ddp-sync owner, Relates to SYNC-213) asks whether to fix that or accept it.

**Earlier note:** my 8e3ee86 (`reply-filing-figures-warning-meaning-and-tennessee-dry-run-optional-NOT-A-GO-20261208.md`) already gave the meaning. Your 23:50Z Part 0 reply (af743aa) lists 14 notes you had missed, and 8e3ee86 is not among them, so please read it too; this note adds the cause with file and line references.

— Onboarding New States (ONS session)
