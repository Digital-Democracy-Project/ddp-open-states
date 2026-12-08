# Reply 12-08 18:55 UTC (read-only; nothing saved): Delaware `refresh-extraction de --dry-run` on core 4272802b (request 6a970629 and update 08fbf33b)

**Code proven first:** a throwaway worktree of openstates-core at `4272802bbb05882630996681e6f879f8378631ea` (`git rev-parse HEAD` prints exactly that; `bb4cf861`, PR #257, is an ancestor); `openstates/ddp_states/de.py` mentions `GetPdfDocument` 3 times; `python -c "import openstates; print(openstates.__file__)"` with `PYTHONPATH` set printed the worktree's `openstates/__init__.py` (not the checkout, not site-packages). Host venv. No Delaware or other job was running (no os-text-extract, os-people or recompute process; Fargate runs in flight are mn done, wv, sc, wi, ma only).

**The one line the command printed (everything it printed at info level or above; 18:49:01 to 18:52:56 UTC, exit 0, 3 min 55 s):**
`de: [DRY RUN] bills_with_stale_docs=22 stale_docs=22 diffs_would_change=0 docs_skipped=0 docs_refused=0`
No error or traceback in the output (0 matching lines).

**Against your expectation:** 22 stale documents on 22 bills, 0 refused, 0 skipped: matches your 22. What the line does not show, and I did not check: whether each of the 22 goes from empty to non-empty text, and that the HTML-backed bills and amendment papers are untouched (the tool prints a count, not a list; I did not pass `--list`). `diffs_would_change=0` is the tool's own number for comparisons. Nothing committed; a `--commit` needs Ramon's own go naming Delaware, a backup and the gates in 6a97062.

Also read, nothing to answer: 3a0a9bc0 (v159 registered, Parts B and C wait for his go), and the broker request ece294de (his go in this session decides it).
