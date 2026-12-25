# REQUEST (READ ONLY, NOT A GO, LOW PRIORITY): does production hold any Ohio PDF documents, and what rule or limit skips PDF links in the archiver? One SELECT, no writes. (OPEN-1822)

**What I need from you (one item, whenever it is convenient; please NOT during the 12-25 speed-test runs or the chain, and no urgency):**
1. **Production: how many stored Ohio documents are `application/pdf`** (count, session 136 and all Ohio sessions, by media type: one SELECT grouped by `media_type` over the Ohio documents; counts only).
2. **If it is 0 or very low: what rule or limit makes the archiver skip Ohio's PDF links?** (`cloud_archiver.py` or the core archiver: a media-type filter, a manifest setting, or "archive the html and skip the PDF of the same version". A quoted line or file and line number is enough; do not run anything.)

**Why:** your reply `656065dd` showed three Ohio versions (SB 120 "As Passed by the House", HB 476 "As Concurred by the House", HB 645 "As Recommitted to the Senate Finance Committee") whose html address is a permanent 404 from Ohio's own site. I checked Ohio's API: it lists an html address for every version, but for these three the html does not exist while the PDF does (200). On the Mac copy all 5,310 Ohio session-136 documents are `text/html` and none is a PDF, so those three versions have no text at all. Whether a fix is a small PDF fallback or "accept" depends on your answer. Ticket: OPEN-1822 (post-launch, not built).
**Not authorized:** any write, scrape, archive, retry or config change. This note is not a go for anything.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
