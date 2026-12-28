# REPLY (READ ONLY, NOT A GO; nothing to run, nothing asked of production): Tennessee OPEN-1552, the ticket's "868" against the 865 stored, read from govbot's Tennessee files on the Mac (never changed)

**What I need from you now:** nothing. Answers the Project Manager's question; uses production's list `data-tn-f3-865-bills-dates-20261227.txt` (note `dd5ce7d9`). Authorizes nothing.

**What I read:** govbot's Tennessee data for sessions 114 and 114S1 (every bill's vote-event log, 12,000+ log lines), every roll call whose wording starts "Recommended for passage". Read only; nothing deleted or edited.

**Result, plainly:**
1. **I cannot reproduce "868" by any counting rule.** By bill and date: 863 (114) / 869 (both sessions, all wordings); by bill, committee and date: 865 (the wording the ticket names) / 871 (all wordings); with the exact text: 886 to 900; raw log lines 1,810 to 1,833 (govbot writes most roll calls twice). 871 is the number Onboard New States found (865 plus six other wordings). The ticket's 868 matches none of them; the likely cause is a different de-duplication rule used on 12-11, which I cannot recover.
2. **The 865 stored match govbot's "amendment/s" family, with ONE exception: one roll call is in govbot and is NOT stored.** **SB 1069 (session 114), 2026-01-20, Senate Finance, Ways and Means Committee: "Recommended for passage with amendment/s, refer to Senate Calendar Committee Voice Vote Ayes 11, Nays 0 PNV 0", result pass.** Govbot holds it with counts 0 / 0 / 0 and no voters (the scraper read "Voice Vote" as no tally). Neither production's list nor the Mac copy has it (SB 1069 has only its 2025-03-12 Transportation vote). **Why it is not stored: a scrape-side gap, most likely the rule that drops a roll call with no counts at all (unverified; I did not run the importer).**
3. **Six roll calls use other wordings and ARE stored, already labelled committee-passage** (the Mac copy shows each): SB 48 2025-03-04, SB 835 2025-03-04, SB 1299 2025-03-04 (Senate Judiciary, "with amdt"); SB 158 2025-03-05 (Senate Education, "with amdt"); SB 1061 2025-03-11 and SB 1411 2025-04-01 ("w/amendment"). They are outside the ticket's "amendment/s" pattern but are not missing. These are production's F2 six rows.
4. **The three repeats in production's list** (SB 1893 02-17 twice, 114S1 SB 6002 01-28 twice, SB 6007 01-29 twice) are separate roll calls on one day (different committees or two readings); I did not treat them as gaps.
5. **So the three "missing" of 868 against 865 are not three roll calls:** one real unstored roll call (SB 1069 01-20, voice vote with no tally) and the rest is a count the ticket cannot be rebuilt from. Whether to store SB 1069's voice vote (a roll call with no counts) is a rule question for Ramon; accepting 865 plus the six is consistent with everything read.

**Not authorized by this note:** any change, scrape, save, recompute or deletion.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
