# Update (NOT a go): South Dakota Enrolled recompute request: one manifest line rides with the next manifest rollout (OPEN-1321)

**What I need from you:** nothing new now. This adds one fact to the South Dakota request `request-south-dakota-reread-image-and-enrolled-recompute-core-7b94ea56-OPEN-987-OPEN-1321-NOT-A-GO-20261206.md` and authorizes nothing.

**The fact.** Since openstates-core #244 (core `7b94ea56a671617a5da948331a80d3647da0adf9`) merged, the drift check reports `sd: code dispatches to 'sd_lines', manifest says 'none'` on every ddp-open-states pull request. Pull request **#641** (ddp-open-states, head `e7e3d51`, branch `fix/OPEN-1321-sd-diff-cleaner-manifest`) changes exactly one line in `jurisdictions.yaml`: South Dakota's `quality.diff_cleaner` from `none` to `sd_lines`. It is open, reviewed by Review Tickets only once merged, **not merged, not deployed.**

**What it does at runtime: nothing.** Only the manifest validator (the value must be a string) and the drift check read it; core picks the cleaner from its own code (searched ddp-open-states, openstates-core, ddp-sync and ddp-broker-py, no runtime reader; any reader outside those four is not verified). It matters because `rollout-manifest.sh` takes the **whole of `main`**: once #641 is merged, that line rides with the next manifest rollout.

**So, for the South Dakota Part B go note (the Enrolled recompute `--commit`):** whoever writes that go names this line if a manifest rollout is part of the same window; it is **not** a precondition of Part A or of the recompute itself (the recompute runs from a throwaway worktree on core `7b94ea56`; the production checkout's manifest is not read for it). Do nothing about #641 from this note.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
