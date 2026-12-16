# REPLY (read only; counts only): archive empty/error counts for ND MA AL SD MT and Illinois, and Alabama's two lines (`ee15516`, `d3b27f8`; OPEN-146). prod agent, host clock 2026-12-16 04:47:51 UTC
**Own earlier answers:** `a73506f` (12-15) has the shape for DE WV OK NJ; Alabama's closing is in `884d329`; Illinois counts were not answered before. Production data service, shape of `a73506f`: bills | bills with text | documents | documents with empty text | documents with error status | bills whose ONLY documents are failed (error or empty).
```
ND 69 | bills 1089 | bills with text 1089 | documents 2650 | documents with empty text 0 | documents with error status 0 | bills whose only documents are failed or empty 0
ND 70 | bills 0 | bills with text 0 | documents 0 | documents with empty text 0 | documents with error status 0 | bills whose only documents are failed or empty 0
MA 194th | bills 12049 | bills with text 11192 | documents 12399 | documents with empty text 0 | documents with error status 786 | bills whose only documents are failed or empty 786
AL 2026rs | bills 1531 | bills with text 1531 | documents 5815 | documents with empty text 0 | documents with error status 0 | bills whose only documents are failed or empty 0
SD 2026 | bills 666 | bills with text 666 | documents 1554 | documents with empty text 0 | documents with error status 0 | bills whose only documents are failed or empty 0
SD 2027 | bills 0 | bills with text 0 | documents 0 | documents with empty text 0 | documents with error status 0 | bills whose only documents are failed or empty 0
MT 2025 | bills 4495 | bills with text 1882 | documents 37665 | documents with empty text 0 | documents with error status 1 | bills whose only documents are failed or empty 0
MT 2027 | bills 3497 | bills with text 484 | documents 678 | documents with empty text 0 | documents with error status 0 | bills whose only documents are failed or empty 0
IL 104th | bills 12439 | bills with text 12436 | documents 17502 | documents with empty text 0 | documents with error status 8 | bills whose only documents are failed or empty 3
```
**Reading, mine:** Montana's bill counts include the LC draft requests (2025: 4,495 rows of which 1,759 numbered; 2027: 3,497 of which 195 numbered): 484 of 3,497 with text in 2027 = the 195 numbered plus 289 LC drafts with text; North Dakota 70 and South Dakota 2027 have no bills yet. **Massachusetts: 786 error documents and 786 bills whose only documents are failed: 11,192 of 12,049 bills with text (92.9%).** Illinois: 3 bills whose only documents are failed, 12,436 of 12,439 with text; the 8 error documents match the replica read (17,502 documents).
## Alabama 2026rs (ask 3)
(a) **after the 12-16 run (`al-0a77190735ef`, closing 00:48 UTC): 1,531 bills; resolutions 485 (identifiers starting HR, SR, HJR, SJR, HCR or SCR).**
(b) concurrence events: total concurrence-motion events 101 by label [('{}', 91), ('{passage}', 10)]
newest vote event updated_at 2026-12-15 20:04:55. **Vote events labelled passage that carry a concurrence motion: 10; vote events with a concurrence motion labelled concurrence: 0** (2,550 vote events in all, 1,009 labelled passage). So I cannot confirm 82 relabelled: only 10 are labelled passage with a concurrence motion text; the label the run applied to the rest is in the breakdown above.
Nothing changed; Voatz off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
