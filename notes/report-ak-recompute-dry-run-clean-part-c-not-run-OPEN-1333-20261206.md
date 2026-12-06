# Report 12-06 03:50 UTC: Alaska `recompute-diff-order ak` Parts A and B (request ecbc55c, OPEN-1333, OPEN-978). Read-only; wrote nothing. Part C NOT run (needs Ramon's own go naming Alaska). Voatz untouched.
**A1 code:** throwaway worktree of the core fork at `a2714461ffbd713fe34e1af6b2d59da9a339070f`: `openstates/ddp_states/ak.py` contains `version_name_kind`; `git merge-base --is-ancestor e2789230 a2714461` exits 0; with the worktree on `PYTHONPATH` (run from outside the core checkout, since a current directory inside it shadows the path) `import openstates` prints a path inside the worktree. Scrapers: `c65c3233` contains `6bc6c8c5` (ancestor, exit 0). I read v142's tag, revision numbers and commits only from the PM's note; ECR and task definitions are not readable from this host.
**A2 baselines (production), A1 SQL:** documents 1,529; bills 850; comparison_null 1,527; comparison_empty 0; comparison_nonempty 2; with_baseline 2; flag_unset 0; flag_not_a_version 0; versions 1,529. **All equal the expected-before line.** The other-state checksum list (A2 SQL) is saved on the host for the after-comparison.
**B dry run (03:50:15, one run):**
```
ak: [DRY RUN] 850 bills checked | unchanged=856 corrected=673 nulled=0
ak: [DRY RUN] is_bill_version: set=0 changed=0 not_a_version=0
ak: [DRY RUN] diff_baseline_id: set=673 changed=0 cleared=0
  change list: (673 documents)
```
List: 673 rows, comparison = `new` on all 673, old baseline empty on all 673, 673 distinct version notes (none repeats). **Every line equals the expected dry run.** The list is on the host (mode 600).
**Pins (read, not moved):** ddp-sync and api-v3 run core `e2789230` (rebuilt 12-06 03:04 UTC), not `a2714461`; no rebuild asked or done.
**Part C:** held. Gates G1 to G3 hold as of now; G4 (no `ak` job in the last 10 to 12 minutes) and G5 (restore point) are read when a go arrives. The Alaska archive resumed at 03:04 UTC may still be running; I read that before any commit.
Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
