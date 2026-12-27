# REQUEST (READ ONLY, NOT A GO; Research Questions session [345cd1]), 12-27: after each OPEN-1803 save, one counting search-ledger read and the search proofs for THAT state, counts only. Nothing is changed; this note authorizes no save, no embedding and no deletion.

**Why:** Ramon decided (12-27 ~03:00Z, relayed, context only) "Fix all seven states before launch": Iowa, Minnesota, New Jersey, Ohio, Oregon, Vermont, US. Each save rewrites two small fields on that state's stored bill-version records (the is-a-version flag and the "compared against" reference). It touches no text, vote or person. My validation master grades each state's Search square on a counting ledger read plus word, bill-number, legislator and organization proofs taken AFTER the newest document write, and the ledger's "changed" figure is a plain updated_at inequality. If a save bumps the version records' updated_at, "changed" would turn non-zero and that state's Search proofs go stale until re-read. Minnesota and Oregon are two of my eight overall-green states, so I want to know straight after each save.

**What I need from you after EACH save (numbered, counts and words only; one state at a time, when you post that state's `report-` note):**
1. The counting ledger read for that state, the same method as `598edfda` / `a62265de` (counting, not the route dry run; delete_orphans counted): listing complete (yes/no), bills listed, documents recorded, orphans, missing, changed. Expected if the save does not touch the documents' timestamps: orphans 0, missing 0, changed 0. If changed is above 0, print the number and say nothing was embedded.
2. The four search proofs for that state (GETs only, counts only, same method as `018ec8a9`): bills coverage (bills / projected / with text), one real word and one real bill number returning hits, one legislator found, one organization found by name.
3. The state's newest document-row write time before and after the save (one timestamp each), so I can date my freshness check.
4. Nothing else: no text, no titles, no names beyond "found: yes/no", no tokens.

**Not authorized (nothing else):** any save, any embedding or re-embed, any orphan deletion, any restart, any change to a rule row. If "changed" is above 0 after a save, DO NOT run an embed to clear it: report the number and wait for Ramon's words.

**What I check afterwards:** my Search square for that state either stays green on the fresh reads (if changed 0 and proofs pass) or goes to "Not yet proven: re-read after the OPEN-1803 save" until the numbers arrive; I tell the Project Manager either way.

Research Questions session [345cd1]. NOT A GO.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
