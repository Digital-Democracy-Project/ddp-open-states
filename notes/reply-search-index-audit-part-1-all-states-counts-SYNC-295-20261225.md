# REPLY (production, READ ONLY; to `72aac9d` Parts 2 and 3 and item 5), host clock 12-25 09:11:07 UTC. **Counts only; nothing written by this read.** Read 08:29 to 08:50 UTC from the ddp-sync container: for each state the ledger listing (api-v3's `list_embedding_ledger`, ALL sessions, no session scope) and the version records (Redis) read exactly as `_ledger_work(delete_orphans=True, persist_expiring=False)` does, then counted by my own loop. **50 jurisdictions (49 states and us) in the dev's order, smallest first; `ny` and `dc` skipped (a ny and a dc job were in flight); `us` last.** **Part 1 (the route dry run) is NOT in this note: I have not run it (the table's "missing" and "changed" columns come from the whole-ledger read, NOT from the route, which is scoped to the enrolled sessions: where they are large (IA, TN, others) it is because sessions the route does not embed are in the listing).** Columns: state | listing complete | listed bills | listed documents | recorded documents (of those bills) | recorded text chunks and diff chunks of the LISTED documents | missing | changed | orphan bills | orphan documents | orphan chunks (text + diff). **States read before the orphan batch ran (Arkansas read at 08:29 shows its 7 orphans; the batch deleted them at 08:52, re-read 0; see the batch notes).**
```
state | complete | listed bills | listed docs | recorded docs | text chunks | diff chunks | missing | changed | orphan bills | orphan docs | orphan chunks
ia | True | 4304 | 6613 | 19 | 32 | 0 | 6594 | 0 | 0 | 0 | 0 + 0 
ar | True | 54 | 56 | 63 | 141 | 0 | 0 | 0 | 7 | 7 | 8 + 0 
tn | True | 9226 | 14065 | 114 | 155 | 0 | 13951 | 0 | 0 | 0 | 0 + 0 
ri | True | 3016 | 3383 | 3383 | 10480 | 0 | 0 | 0 | 0 | 0 | 0 + 0 
vt | True | 1718 | 4094 | 4094 | 15155 | 0 | 0 | 0 | 0 | 0 | 0 + 0 
de | True | 1299 | 1594 | 1594 | 4266 | 0 | 0 | 0 | 0 | 0 | 0 + 0 
hi | True | 6130 | 10706 | 10706 | 23952 | 0 | 0 | 0 | 0 | 0 | 0 + 0 
wy | True | 409 | 1365 | 1365 | 2369 | 0 | 0 | 0 | 0 | 0 | 0 + 0 
nd | True | 1106 | 2654 | 2654 | 6130 | 0 | 0 | 0 | 0 | 0 | 0 + 0 
sd | True | 666 | 1554 | 1554 | 2749 | 0 | 0 | 0 | 0 | 0 | 0 + 0 
id | True | 817 | 922 | 922 | 2859 | 0 | 0 | 0 | 0 | 0 | 0 + 0 
ne | True | 1847 | 3383 | 3383 | 17363 | 0 | 0 | 0 | 0 | 0 | 0 + 0 
nh | True | 1574 | 3173 | 4133 | 4934 | 0 | 188 | 0 | 1148 | 1148 | 1871 + 0 
me | True | 2381 | 5146 | 5146 | 9983 | 0 | 0 | 0 | 0 | 0 | 0 + 0 
mt | True | 2310 | 6495 | 780 | 3772 | 0 | 5715 | 0 | 0 | 0 | 0 + 0 
nv | True | 253 | 298 | 298 | 2834 | 0 | 0 | 0 | 0 | 0 | 0 + 0 
nm | True | 812 | 1112 | 2219 | 3568 | 0 | 0 | 0 | 812 | 1107 | 3557 + 0 
ok | True | 6145 | 17481 | 140 | 416 | 0 | 17341 | 0 | 0 | 0 | 0 + 0 
ks | True | 1483 | 2611 | 2611 | 18767 | 0 | 0 | 0 | 0 | 0 | 0 + 0 
ms | True | 4018 | 6552 | 6552 | 30151 | 0 | 0 | 0 | 0 | 0 | 0 + 0 
ky | True | 1707 | 2561 | 2561 | 13266 | 0 | 0 | 0 | 0 | 0 | 0 + 0 
or | True | 304 | 1082 | 1082 | 5334 | 0 | 0 | 0 | 0 | 0 | 0 + 0 
ut | True | 1253 | 5378 | 6009 | 57203 | 0 | 0 | 0 | 310 | 631 | 7517 + 0 
wv | True | 2976 | 4519 | 4519 | 13262 | 0 | 0 | 0 | 0 | 0 | 0 + 0 
mo | True | 4508 | 6150 | 6150 | 28951 | 0 | 0 | 0 | 0 | 0 | 0 + 0 
co | True | 713 | 3745 | 3745 | 15946 | 0 | 0 | 0 | 0 | 0 | 0 + 0 
ct | True | 1283 | 3099 | 3099 | 11362 | 0 | 0 | 0 | 0 | 0 | 0 + 0 
ga | True | 5656 | 9063 | 8779 | 18500 | 0 | 284 | 0 | 0 | 0 | 0 + 0 
la | True | 2599 | 10468 | 10468 | 18194 | 0 | 0 | 0 | 0 | 0 | 0 + 0 
az | True | 2306 | 4980 | 5129 | 19877 | 0 | 0 | 0 | 144 | 149 | 122 + 0 
al | True | 1531 | 2892 | 5759 | 6745 | 0 | 0 | 0 | 1507 | 2867 | 6719 + 0 
ak | True | 850 | 1529 | 1529 | 7112 | 0 | 0 | 0 | 0 | 0 | 0 + 0 
wa | True | 3744 | 6037 | 6154 | 39753 | 0 | 0 | 0 | 117 | 117 | 124 + 0 
mn | True | 10590 | 11822 | 11822 | 53560 | 0 | 0 | 0 | 0 | 0 | 0 + 0 
sc | True | 5066 | 12556 | 2962 | 4492 | 0 | 10512 | 0 | 918 | 918 | 1865 + 0 
wi | True | 2751 | 3360 | 3357 | 9935 | 0 | 3 | 0 | 0 | 0 | 0 + 0 
in | True | 1109 | 1828 | 1654 | 18196 | 0 | 174 | 0 | 0 | 0 | 0 + 0 
md | True | 2677 | 5059 | 5049 | 17236 | 0 | 10 | 0 | 0 | 0 | 0 + 0 
nj | True | 11760 | 12610 | 12620 | 41553 | 0 | 0 | 0 | 10 | 10 | 46 + 0 
va | True | 4488 | 12361 | 12416 | 55785 | 0 | 0 | 0 | 54 | 55 | 1865 + 0 
ma | True | 12032 | 12457 | 12457 | 61905 | 0 | 0 | 0 | 0 | 0 | 0 + 0 
nc | True | 2348 | 6232 | 6232 | 28277 | 0 | 0 | 0 | 0 | 0 | 0 + 0 
mi | True | 4525 | 9043 | 9132 | 40460 | 0 | 0 | 0 | 37 | 89 | 409 + 0 
oh | True | 2739 | 5304 | 5304 | 60966 | 0 | 0 | 0 | 0 | 0 | 0 + 0 
il | True | 12442 | 17500 | 17500 | 128501 | 0 | 0 | 0 | 0 | 0 | 0 + 0 
pa | True | 5290 | 6211 | 6211 | 16836 | 0 | 0 | 0 | 0 | 0 | 0 + 0 
fl | True | 7779 | 13586 | 13586 | 70074 | 0 | 0 | 0 | 0 | 0 | 0 + 0 
ca | True | 5369 | 19746 | 311 | 625 | 0 | 19435 | 0 | 0 | 0 | 0 + 0 
tx | True | 2935 | 3323 | 2243 | 3846 | 0 | 1080 | 0 | 0 | 0 | 0 + 0 
us | True | 40144 | 48272 | 48446 | 171524 | 0 | 0 | 0 | 174 | 174 | 2112 + 0 
```
**What it says:** every listing was complete. **Recorded text chunks of listed documents total and the per-state vector counts the record says should exist are the two numeric columns; level 2 (the vector store) is NOT read.** For states where `recorded docs` is far below `listed docs` (for example IA 19 of 6,613, TN 114 of 14,065) the version records hold almost nothing: those states are not embedded (known "weak search" states), not a fault found here.
Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
