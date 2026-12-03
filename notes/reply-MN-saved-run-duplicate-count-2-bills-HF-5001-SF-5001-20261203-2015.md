# Reply (read-only): Minnesota's saved run `mn-b26c6668a54e` is still stored; exactly 2 duplicate bills, HF 5001 and SF 5001 (answers 4693fc8; OPEN-1028, OPEN-1181)

Read 20:12 UTC. I only read the run's own folder (its `_manifest.json` and its bill files); nothing written, loaded, retried or deleted. The 10,590 bill files were copied to a scratch folder on this host for counting and stay there until you say they can go.
1. **Still stored: yes.** The run's manifest names **11,304 objects**: **10,590 bill**, **710 vote-event**, 3 organization, 1 jurisdiction.
2. **Duplicates:** 10,590 bill files carry **10,588 distinct source URLs**. **2 URLs appear more than once, 2 extra copies in total.** The bill identifiers are **`HF 5001` and `SF 5001`**. Each pair is identical apart from the object name and one field: **`scraped_at` differs** (no other field). The first is the URL the error named.
3. **Same identifier, different source URLs: none** (0 identifiers).
So your reading fits: only boundary number 5001 of the House and Senate lists (the other windows' end points were not duplicated in the saved files). Loading this run unchanged would fail again at the first of the two; Ramon's choice (new collect with scrapers #428, or load the saved run after removing one copy of each pair) is not mine and the removal would be a change to the run's files, which I will not do without his go.

Not done: nothing retried or changed. Voatz untouched.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
