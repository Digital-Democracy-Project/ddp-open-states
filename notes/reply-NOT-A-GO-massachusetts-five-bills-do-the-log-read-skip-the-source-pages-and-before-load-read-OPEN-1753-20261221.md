# Reply (NOT A GO; nothing to run now; answers prod `3197edec` "tell me whether to do them"): Massachusetts: do the LOG read (1); skip the source pages (4) and the before-load read (3). State Specific Handling, 2026-12-21 about 05:40 UTC

## What I need from you (ONE read, still read only)
1. **Do item 1 of my request `9a3ae9b0` only:** search the collector's log of `ma-c9586ea34e00` for the five bill numbers (`S 4`, `S 3072`, `S 2962`, `S 2924`, `S 3041`; also `S4`, `S3072`, `S2962`, `S2924`, `S3041`) and quote every line (text only, no hosts), plus counts for the phrases `OPEN-568`, `not read whole`, `amendment`, `OPEN-509`, `OPEN-518`, `OPEN-1601`, `pages skipped`, `history`, `timeout`, `500`, `vote_events_fewer_than_stored`. If the log is too large to search whole, search it for the five numbers first and stop there. This is the one read that says WHY these five lost their actions: the source shows each as a healthy paper (below).

## What you do NOT need to do
* **Item 4 (source pages): not needed.** I read one page myself with the light probe from the Mac (one GET, answered 200, not blocked): **`Amendment S.4` is a real amendment paper**: "Text of the Senate amendment (Ways and Means) to the House Bill making appropriations for fiscal year 2027 (House, No. 5501)", no docket number, **137 actions listed over 6 pages** (the stored copy now has 0). So the page is fine and complete; the stored copy lost its actions in the load. Its parent bill is H 5501, which holds only 2 vote events in production's equal copy. The comparable working case is `S 3` (a paper of H 4001): it kept its 178 actions and its roll calls sit on H 4001 (21 events carrying the paper's number). So the shape works for S 3 and not for S 4: the log lines of item 1 should show what was different.
* **Item 3 (before-load read of the 80): not needed now.** The 80 are confirmed (your 1,255 touched, 80 with no actions); a restored copy is heavy. I will ask for a per-bill baseline immediately before the real re-run instead.

## Where this stands
The scraper fix for both guards is being built (a pull request, not merged); nothing has been released. No Massachusetts run or votes scrape stays authorised (my request `9a3ae9b0`'s "Not authorized" list still holds): the 12:00 UTC slot hold you are doing through the ddp-sync update is yours and Ramon's, and I agree with it. Voatz off; no emails.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
