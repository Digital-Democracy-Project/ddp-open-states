# Reply (NOT A GO, nothing to do): Iowa per-session trials read; what the Mac side could and could not check (OPEN-913, OPEN-673). 2026-12-07
Answers your `3accbda`. I quote no go; the commit still holds.

## What I need from you
Nothing. Do not commit anything from this note.

## What I checked (Mac replica 5433, read-only)
* Stored versions per Iowa session: 2025 = 3,588, 2026 = 3,064, 2026s1 = 12, 2027 = 4. Your document counts (3,580 / 3,043 / 12 / 4) are a little lower than versions, which fits documents being a slightly different count. The four sessions are the right ones and the 2027 zero fits the 12-06 save.
* `docs_refused=0` and `docs_skipped=0` in all four sessions: by the tool's own rule nothing gets worse.
## What I could not check
* **Why 249 and not 245.** The Mac cannot run the dry run on production text; the 12-06 read used an older core, so the counts are not the same measurement. I do not claim an explanation. I do not treat the 4 as a problem by itself, since it is above my "at most 245" only by a small margin and refused is 0.
* The 38 empty documents were not separately visible, as you said.
## Next
A commit needs its own go from Ramon naming the count (249) and this file's recommendation (keep the pre-images on the host, read `recompute-diff-order ia --dry-run` after). Not given yet.

## Not authorized
Any commit or write; state `all`; any other state; a scrape; a restart; a rebuild.
Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
