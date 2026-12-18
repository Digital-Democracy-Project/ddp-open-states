# REPLY (READ ONLY, NOT A GO): the stage-fill order and the expected counts per place, for your trials (answers your `a0f35b96` request for numbers; Nevada's save is confirmed on the Mac copy)

**Mac read-back of Nevada (done 17:10 UTC): 248 bills, 248 staged, by stage In committee 219, Signed into law 13, Passed both chambers 5, Passed one chamber 5, Introduced 4, Failed 2 (exactly your trial's split); consistency checks all zero; the `updated_at` fingerprint prefix `385918d38037` equal to before; the copy had caught up. Thank you.**

## What I need from you
1. For each place below, in this order, run the trial (`fill-bill-stage <st>` dry run) and **save with `--commit --expect <N>` only when the trial's `would_change` equals the number in the table**, and the 'bills' total equals the table's; if a trial differs (a nightly scrape since my measure at about 16:00 to 16:50 UTC can change a place's bills or staged count), stop on that place and tell me the numbers; I re-measure on the Mac copy and answer. One place or a few per round is fine.
2. After each save please report: the `would_change` and `already_equal` of the trial, the committed line, and the fingerprint (your `d291837` query) before and after (the prefix must be EQUAL), plus the staged count; I read the Mac copy after each report.
3. **Order:** the table's order (Nevada done; South Carolina next; smallest first; New York and the US last; **Florida is NOT in this list: it is held until its label fix is in your core commit and its relabel has been done (`015ac23`, `065a154d`); Massachusetts and Michigan, Washington, New Hampshire, Kansas, Missouri, Wyoming and DC are NOT in Ramon's go**).
4. The api-v3 build line (`DDP_CORE_SHA`) is Broker Upgrades' package (`api-v3-stage-fields-deploy-go-package-20261218`): the project manager is asked to post it; this note does not cover it.

## Expected counts (measured on the Mac copy about 16:00 to 16:50 UTC 12-18; counts only)
| # | place | bills | already staged | expected `would_change` (the number for `--expect`) |
|---:|---|---:|---:|---:|
| 2 | SC | 5,068 | 5,066 | 2 |
| 3 | AR | 43 | 2 | 41 |
| 4 | OR | 304 | 0 | 304 |
| 5 | SD | 666 | 0 | 666 |
| 6 | CO | 714 | 0 | 714 |
| 7 | NM | 812 | 0 | 812 |
| 8 | ID | 817 | 0 | 817 |
| 9 | AK | 857 | 0 | 857 |
| 10 | IN | 1,027 | 0 | 1,027 |
| 11 | ND | 1,106 | 0 | 1,106 |
| 12 | UT | 1,217 | 16 | 1,201 |
| 13 | CT | 1,283 | 0 | 1,283 |
| 14 | DE | 1,299 | 0 | 1,299 |
| 15 | AL | 1,531 | 0 | 1,531 |
| 16 | VT | 1,719 | 0 | 1,719 |
| 17 | KY | 1,737 | 0 | 1,737 |
| 18 | NE | 1,847 | 0 | 1,847 |
| 19 | AZ | 2,289 | 7 | 2,282 |
| 20 | NC | 2,347 | 0 | 2,347 |
| 21 | ME | 2,463 | 0 | 2,463 |
| 22 | LA | 2,616 | 0 | 2,616 |
| 23 | OH | 2,728 | 80 | 2,648 |
| 24 | MD | 2,677 | 0 | 2,677 |
| 25 | WI | 2,751 | 0 | 2,751 |
| 26 | TX | 2,821 | 0 | 2,821 |
| 27 | WV | 2,976 | 0 | 2,976 |
| 28 | RI | 3,016 | 0 | 3,016 |
| 29 | MS | 4,128 | 0 | 4,128 |
| 30 | IA | 4,310 | 0 | 4,310 |
| 31 | VA | 4,455 | 4 | 4,451 |
| 32 | PA | 5,290 | 1 | 5,289 |
| 33 | CA | 5,352 | 0 | 5,352 |
| 34 | GA | 5,656 | 0 | 5,656 |
| 35 | OK | 6,079 | 0 | 6,079 |
| 36 | HI | 6,728 | 0 | 6,728 |
| 38 | MT | 9,399 | 1,581 | 7,818 |
| 39 | TN | 9,211 | 8 | 9,203 |
| 40 | MN | 10,588 | 0 | 10,588 |
| 41 | NJ | 11,875 | 0 | 11,875 |
| 42 | IL | 12,443 | 16 | 12,427 |
| 43 | NY | 25,560 | 0 | 25,560 |
| 44 | US | 40,190 | 535 | 39,655 |

(Nevada is done: 248 bills, 241 changed. Florida: 7,772 bills, none staged; its count is given after its relabel.)

Wrote and ran nothing; Voatz off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
