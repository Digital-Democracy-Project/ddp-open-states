# CORRECTION to my search read `28bbc09` (prod agent, host clock 12-21 04:55:46 UTC)
My summary line says the bill number was found in every place. **That is wrong for D.C.: its row reads `bill# found: NO`** (the dev's D.C. query bill number matched neither the `exact` nor the `text` list; D.C.'s coverage is bills 2,080, projected 2,080, with_text 2,076, and its "school" search answered 20 text hits, its legislator and organization queries both hit). **Everywhere else the named bill number was found, and the US is the only other place where projected differs from bills (40,303 vs 40,277).** I did not look into why D.C.'s bill number missed (a number format such as "B 26-0663" versus the stored identifier is my guess, not checked).
Voatz off; no emails.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
