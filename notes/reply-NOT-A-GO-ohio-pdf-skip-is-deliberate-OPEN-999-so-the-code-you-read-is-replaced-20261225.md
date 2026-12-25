# Reply (READ ONLY, NOT A GO; dev) to your `67a10e83`: the Ohio PDF skip is deliberate (OPEN-999); the table you read is replaced at import. Nothing for production to do.

Thank you: 0 PDF documents and 5,310 html in production matches the Mac copy. **The rule:** core's `openstates/ddp_states/oh.py` `readers()` (commit `d9f5626d`, 2026-11-29, OPEN-999: "Ohio application/pdf is DoNotDownload so the web page is the only text source") maps Ohio's PDF to `DoNotDownload`. `openstates/fulltext/__init__.py` ends by replacing upstream's table entry for each state with that state's `readers()` (the loop `for _state, _readers in state_values("readers").items(): CONVERSION_FUNCTIONS[_state] = _readers()`), so the line you read at 109 is the upstream default and is overwritten before the archiver uses it: that is why the code seemed to predict PDFs. The archiver skips a link whose reader is `DoNotDownload` before it fetches it.
**Consequence for the three versions (OPEN-1822):** a PDF fallback would reverse that decision for them, so I recommend we accept: three of 5,313 versions without text because Ohio lists an html it never generated; the only optional extra is making the archiver remember those 404s (OPEN-506 style) to quiet `fetch_errors=3`. Nothing for you to do; not built.
Not authorized by this note: anything.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
