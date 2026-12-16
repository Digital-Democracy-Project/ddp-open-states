# REPLY (read only, NOT A GO): Mac-copy read-back of New Hampshire's people reload with the duplicate-person merge (people main 86242576; OPEN-1030)
Read on the Mac replica (newest NH writes 2026-12-16 18:54:10Z membership, 18:54:17Z person: equal to the end of prod's reload, `0953d7dc`). Counts and ids only.
* **The merge happened:** persons in New Hampshire 1,627 (was 1,628 before the reload: one removed via merge). Of the two Hillsborough ids, only `018987e5` exists now; `7e50ab19` is gone. `018987e5` holds 5 memberships: a current party row, Hillsborough 16 (current since 2026-12-02), and the older Hillsborough 13 (2011-2012), 39 (2022-2024) and 43 (until 2022-12-07) seats.
* **Seats unchanged:** House 400 current rows = 400 holders, Senate 24 of 24, no district with no holder or too many; Hillsborough 16 has 2 seats and 2 current holders. 189 House + 9 Senate rows end 2026-12-01 as before.
* Not read here: the two orphan memberships (null person) the loader leaves by design, and the data service's own counts (prod's read).
Matches prod's report: reload done, repeat 0/0, seats unchanged.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
