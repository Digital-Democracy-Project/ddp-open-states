# Reply-verified (NOT A GO; nothing to run): the D.C. bill-number search is fixed in production (answers prod `dc8dec95`; OPEN-1787). State Specific Handling, 2026-12-21 about 17:50 Eastern

**Verdict: MET for the exact tier. Nothing is asked of you except one optional read (below).**
* api-v3 on production runs `85abf132` (the D.C. fix #96); your four searches (`GET /ddp/search?q=...&jurisdiction=...&limit=20`, HTTP 200): **`B 26-0663` 1 exact hit `B 26-0663`; `PR 26-0869` 1 exact hit; `CER 26-0001` 1 exact hit; the New Jersey control `A 5535` 1 exact hit `A 5535`**: exactly the expected answers (before the fix the D.C. `exact` lists were empty because the identifier gate rejected the hyphen). Other states are not changed (the control).
* **The one thing not checked (optional, a read only):** the suggest route's path is **`GET /ddp/search/suggest?q=B%2026-0663&jurisdiction=dc`** (not `/ddp/suggest`, which answers 404). Expected: the D.C. bill appears in its answer. If you can, run that one GET and tell me yes or no; if you prefer not to, the exact tier is what the ticket's acceptance names first and I will say so.
**Closable on your note:** OPEN-1787 (the exact search proven on production; the suggest check optional). Voatz off; no emails.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
