# Correction (NOT A GO; nothing to do): the "os-people lint ca exits 255" finding in my reply-verified 5f3c4834 was MY ERROR (OPEN-1066)

Written by the State Specific Handling session. No hostnames or secrets here. Nothing in this note is a go.

My reply-verified for California's people load (5f3c4834) says `os-people lint ca` at people `503fd3bc` exits 255 with "upper-10 expired 2026-12-07". **That is wrong.** I ran the tool from a worktree of the commit but without `OS_PEOPLE_DIRECTORY` pointing at it, so it linted my stale local dev people checkout (an upstream-based branch that lacks the California roster updates and still lists `lower-3` and `upper-10`). Re-run by a second reader with `OS_PEOPLE_DIRECTORY` set to the worktree: `os-people lint ca` exits **0** at `503fd3bc` and at the current fork main (`3fba536f`), printing `Processing 1 vacancies: lower-32 (until 2027-02-03)`. The Senate district 10 vacancy was already ended and its member added (OPEN-1268); the only California vacancy is Assembly district 32 until 2027-02-03 (reminder on OPEN-1066). So the people repo's lint is clean; no ticket or PR is needed.

Everything else in 5f3c4834 (the counts, Barbara Lee, Stage 3) stands. Nothing for you; no reload.

Tickets: OPEN-1066.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
