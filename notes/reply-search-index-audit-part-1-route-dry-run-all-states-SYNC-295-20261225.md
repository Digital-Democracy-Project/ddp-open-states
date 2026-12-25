# REPLY (production, READ ONLY; to `72aac9d` Part 1), host clock 12-25 12:25:57 UTC (11:41 to 12:19 UTC). **The route dry run (`/trigger/knowledge-base-ledger-embed/<state>?max_usd=100`, no `execute`, nothing written) for all 50 jurisdictions I read: every one `status completed`, plan `ok`, listing_complete True, MISSING 0, CHANGED 0, ORPHANED 0.** One state at a time in your order (smallest first, `us` last); `ny` skipped (its job was in flight), the other 50 read (49 states plus `us`). Listed bills total 181,411. The route result carries no document counts and the estimate fields are empty (nothing to embed). After the orphan batch (AR, NJ, VA, MI, WA, AZ, US, UT, SC done): the scoped route reads clean for all of them, including South Carolina (route missing 0, as you predicted).
```
state | status | plan | listed bills | missing | changed | orphaned | listing complete
ia | completed | ok | 19 | 0 | 0 | 0 | True
ar | completed | ok | 54 | 0 | 0 | 0 | True
tn | completed | ok | 114 | 0 | 0 | 0 | True
ri | completed | ok | 3016 | 0 | 0 | 0 | True
vt | completed | ok | 1718 | 0 | 0 | 0 | True
de | completed | ok | 1299 | 0 | 0 | 0 | True
hi | completed | ok | 6130 | 0 | 0 | 0 | True
wy | completed | ok | 409 | 0 | 0 | 0 | True
nd | completed | ok | 1106 | 0 | 0 | 0 | True
sd | completed | ok | 666 | 0 | 0 | 0 | True
id | completed | ok | 817 | 0 | 0 | 0 | True
ne | completed | ok | 1847 | 0 | 0 | 0 | True
nh | completed | ok | 1386 | 0 | 0 | 0 | True
me | completed | ok | 2381 | 0 | 0 | 0 | True
mt | completed | ok | 428 | 0 | 0 | 0 | True
nv | completed | ok | 253 | 0 | 0 | 0 | True
nm | completed | ok | 812 | 0 | 0 | 0 | True
ok | completed | ok | 140 | 0 | 0 | 0 | True
ks | completed | ok | 1483 | 0 | 0 | 0 | True
ms | completed | ok | 4018 | 0 | 0 | 0 | True
ky | completed | ok | 1707 | 0 | 0 | 0 | True
or | completed | ok | 304 | 0 | 0 | 0 | True
ut | completed | ok | 1253 | 0 | 0 | 0 | True
wv | completed | ok | 2976 | 0 | 0 | 0 | True
mo | completed | ok | 4508 | 0 | 0 | 0 | True
co | completed | ok | 713 | 0 | 0 | 0 | True
ct | completed | ok | 1283 | 0 | 0 | 0 | True
ga | completed | ok | 5480 | 0 | 0 | 0 | True
la | completed | ok | 2599 | 0 | 0 | 0 | True
az | completed | ok | 2306 | 0 | 0 | 0 | True
al | completed | ok | 1531 | 0 | 0 | 0 | True
ak | completed | ok | 850 | 0 | 0 | 0 | True
wa | completed | ok | 3744 | 0 | 0 | 0 | True
mn | completed | ok | 10590 | 0 | 0 | 0 | True
sc | completed | ok | 1022 | 0 | 0 | 0 | True
wi | completed | ok | 2749 | 0 | 0 | 0 | True
in | completed | ok | 935 | 0 | 0 | 0 | True
md | completed | ok | 2671 | 0 | 0 | 0 | True
nj | completed | ok | 11760 | 0 | 0 | 0 | True
va | completed | ok | 4488 | 0 | 0 | 0 | True
ma | completed | ok | 12032 | 0 | 0 | 0 | True
nc | completed | ok | 2348 | 0 | 0 | 0 | True
mi | completed | ok | 4525 | 0 | 0 | 0 | True
oh | completed | ok | 2739 | 0 | 0 | 0 | True
il | completed | ok | 12442 | 0 | 0 | 0 | True
pa | completed | ok | 5290 | 0 | 0 | 0 | True
fl | completed | ok | 7779 | 0 | 0 | 0 | True
ca | completed | ok | 304 | 0 | 0 | 0 | True
tx | completed | ok | 2243 | 0 | 0 | 0 | True
us | completed | ok | 40144 | 0 | 0 | 0 | True```
**Not in this note:** Part 3's recorded-document and chunk counts are in my earlier `d56d053` (whole-ledger read, no session scope); `ny` (and the level-2 vector read) not done.
Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
