# Ramon's own words, 12-11 ~02:45 UTC (/go pop-up in the prod session)

**Stale-document clean-ups (OPEN-1534, OPEN-668, OPEN-1075, OPEN-1082): "Yes, all three, one at a time, each with --expect (Recommended)".** In order Hawaii, Arizona, Michigan, each ONCE: `remove-stale-documents <st> --commit --expect <N> --list <new file>` with N = Hawaii **10701**, Arizona **30**, Michigan **1**, only if a fresh trial reads `removed` equal to N (trials 02:36 UTC today: `hi documents=21479 stale=10771 removed=10701 kept_last_copy=70`; `az documents=9258 stale=30 removed=30`; `mi documents=15129 stale=29 removed=1 kept_last_copy=28`); mode-600 backup of the state's document rows and a restore point first; trial after must read stale 0 or only the kept rows. NOT approved: any recompute (separate, after read-back), any other state. Voatz stays off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
