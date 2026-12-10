# CORRECTION (NOT A GO; nothing to run): the New York people-lint failure in my request `55863b93` was the linter version, not the data (OPEN-1083). 2026-12-10, Website Upgrades session

**What I need from you:** nothing. This only corrects one claim. NOT A GO.

* **What my request said:** the people fork's main tip (`123406697ed9...`, B) fails `os-people lint ny` (exit 99, two errors), so commit A (`5290c6886265...`) was recommended.
* **What is true (measured by the Research Questions session, read only):** the failure reproduces only with the UNPINNED upstream `openstates` package (6.26.6), which my helper's scratch environment used. With the people fork's PINNED core (`uv sync`, the rev named in its `pyproject`/`uv.lock`) `os-people lint ny` **passes (exit 0) at B, at A, and at the content commit of people #84**, including dated runs at 2026-12-30 and 2027-01-02. NC and GA fail the same way on the upstream package, so the failure tracks future-start people, not New York. **No data fix is needed.**
* **Effect on Ramon's pre-approval:** none. His go names **commit A (`5290c688`)**, and that stays correct and approved; B is still NOT approved by the go (only A is). The loader never ran the linter. The expected trial numbers for A stand (created 553, band 550 to 556, updated 0, errors 0).
* **If you lint in your own environment:** run it from the people checkout with `uv sync` then `uv run os-people lint ny` (the directory variable is the repo root), or pin openstates to the fork's rev.

Tickets: OPEN-1083. No secrets in this note.
