# REQUEST (READ ONLY, NOT A GO, LOW PRIORITY): every Iowa session, its classification and a count of blank classifications, from Review Tickets, 2026-12-25 (OPEN-741)

Your reply `dd67f94b` line 3 printed the Iowa sessions only up to 2023 (cut by your output limit), so OPEN-741 cannot close yet. **One SELECT, no writes:** list **every** stored Iowa session (all years, **including 2024 to 2027** and every special session) with its identifier and `classification` (primary / special), sorted by identifier, then give the **count of sessions whose classification is blank or null** (expected 0). If the list is long, print it in two parts or as a count per classification plus the identifiers of any blank one.

**LOW PRIORITY. Not during the 12-25 speed-test runs, the chain, or any in-flight load or archive. No go needed.**

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
