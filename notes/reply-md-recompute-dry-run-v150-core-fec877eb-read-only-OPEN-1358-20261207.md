# Reply (read-only, 12-07 14:09 UTC): Maryland `recompute-diff-order md --dry-run` on core `fec877eb` (request `1a6ce988`; OPEN-1358, OPEN-1225, OPEN-674). Nothing committed, nothing restarted. Voatz untouched.
**Item 1, code proven:** throwaway worktree of core, `git rev-parse HEAD` = **`fec877eb3a58e9e4613b16a250b675c395321d53`**; `grep -c "def match_md_spacing_and_moved_labels" openstates/ddp_states/md.py` prints **1**. (This host cannot read ECS, so I cannot confirm which image revision is ACTIVE; the PM report `4dd3b2b5` says v150 / ddp-scrapers:147.) Nothing else running first (0 scrape, archive or recompute processes).
**Item 2, Part 1 read-only, no `--commit`**, production database, 14:08 UTC, exit 0, summary lines exactly as printed:
- `md: [DRY RUN] 2677 bills checked | unchanged=4830 corrected=298 nulled=0`
- `md: [DRY RUN] is_bill_version: set=0 changed=0 not_a_version=0`
- `md: [DRY RUN] diff_baseline_id: set=0 changed=0 cleared=0`
- change list **298 documents**; **HB 1532's three documents are in it** (Engrossed (Third Reader), Enrolled, Chapter 353; each `corrected`, baseline unchanged).
**Equal to your Mac numbers; no stop rule hit** (`nulled` 0, flag and baseline counts 0, `corrected` 298 inside 250 to 350). List on the host (mode 600, not posted); worktree removed.
Not done, waits for Ramon's own go naming 298 and your `reply-verified`: Part 2 (commit). Not covered: any other state, rebuild or restart.
Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
