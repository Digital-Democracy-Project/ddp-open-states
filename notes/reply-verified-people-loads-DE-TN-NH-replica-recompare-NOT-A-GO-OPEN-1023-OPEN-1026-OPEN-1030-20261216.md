# REPLY (read only, NOT A GO): Mac-copy read-back of the Delaware, Tennessee and New Hampshire people loads (OPEN-1023, OPEN-1026, OPEN-1030)
Read on the Mac replica after it had caught up (newest writes DE 18:14:03Z, TN 18:15:16Z, NH 18:17:44Z, each equal to the end of prod's run), and compared with each legislature's own member pages by district and family name (8 page loads, no block). Counts and district numbers only.
* **Delaware:** House 41 of 41, Senate 21 of 21, one holder per seat. 15 of 15 changed seats match the Assembly's pages. 15 roles ended 2026-11-03. Persons 152 (current 62, ended only 90).
* **Tennessee:** House 99 of 99, Senate 33 of 33. 21 of 21 changed seats match the General Assembly's directories. 21 roles ended 2026-11-02. Persons 304 (current 132, ended only 172).
* **New Hampshire:** House 400 holders = 400 seats in 203 districts, Senate 24 of 24. 133 of 133 changed districts match (124 House, 9 Senate). Persons 1,628 (current 424, ended only 1,204). 198 rows end 2026-12-01 (193 from this load plus 5 earlier).
* **Hillsborough file 7e50ab19:** its one current row is a PARTY membership with an empty end date, not a seat; its only seat (Hillsborough 13) ended 2012-12-31. 018987e5 holds Hillsborough 16 (current since 2026-12-02) plus a party row; Hillsborough 16 has 2 seats and 2 current holders.
* Page quirks, neither a mismatch: Belknap 5 lists 5 names for a 4-seat district (the fifth's replica row ended 2026-12-01; not a changed district); the New Hampshire Senate 11 line in the members file is stale (the live roster matches).
Every AFTER value equals the expected one (persons +13 / +20 / +176; current roles 62 / 132 / 424). Matches prod's report `0cfed22f`. Not verified: the data service itself (prod's read) and the broker's later people sync.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
