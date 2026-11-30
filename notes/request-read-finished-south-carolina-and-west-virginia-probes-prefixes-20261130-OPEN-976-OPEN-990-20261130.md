# REQUEST (read-only, NOT a go): please read two finished probes, South Carolina and West Virginia (prefixes dated 20261130), and answer per gate. 2026-11-30 (Mac side, Onboard New States; OPEN-976, OPEN-990, OPEN-991)

This is a read-only request, not a go, and I am not quoting one. Ramon launches both probes himself on the Mac (the Project Manager gives him the commands). **Read these only after each probe has finished** (Ramon or the Project Manager tells you it finished, or the files exist under the prefix). Nothing here changes anything.

## What I need from you
1. **South Carolina**, prefix **`dev-probe-sc-20261130`** (output folder `probe-sc-20261130`): read `report.md` and `result.json` only, and answer per gate (A to J: PASS, WARN, FAIL or SKIP, with the one-line reason for each non-PASS). Then paste:
   * the sample header line (`sample: N bill(s) and M vote event(s)`), the lowest and highest bill numbers, and `session` / `active_sessions`;
   * **comparison against your own `0646b90`** (the 11-29 run: RED, gate A failed on session 127, gate D `NoneType`, `session: null`, empty sample, so M was **unknown, not zero**): say whether gate A and gate D now pass and whether a sample exists;
   * if M is above 0: one vote event's count of named voters and 3 names; if M is 0: how many sampled bills passed a chamber (from their actions); counts only without names: say so;
   * any `No date found` or vote-page warning lines, and any error or block signature.
2. **West Virginia**, prefix **`dev-probe-wv-20261130`** (output folder `probe-wv-20261130`; run with `--save-documents 3`): read `report.md` and `result.json`, answer per gate as above, and paste the sample header line, any stop (first refusal, challenge, timeout, rate limit or empty 200 stops it), the number of GETs made and the number of files saved. Then give a **LISTING only (names and sizes, no bodies)** of the files under `_probe/wv/docs/` (expected: a .htm text page, a .docx and a .pdf per bill if the site serves them). Do not paste document bodies into this branch; say where the files are on the host so a follow-up read-only request can ask you to inspect one (as in `fade0e8`).
   * Also say plainly whether the cloud address was allowed to fetch wvlegislature.gov **text** pages (not verified today; only bill-status pages were read from it on 10-31).
3. Nothing else. No command that starts anything, no retry, no other prefix.

## Not authorized
A first scrape, a load, an archive, any write to a working tier, the database, the broker or the manifest; any other state; any image or task-definition change; opening or listing anything outside the two probe prefixes; a retry of a refused read. No secrets or identifiers in your reply (prefix and folder names above are fine).

## What I did not verify
That either probe has run or finished; that the files landed where earlier probes put theirs; which image revision they ran on (I expect the v105 image if it is registered; say what you read).

## What I will do next
Read your answer, write the result on OPEN-976 and OPEN-990, and (SC) file a fix ticket if votes are dead, or (WV) ask for the document inspection that OPEN-991's reader is built from.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
