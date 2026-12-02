# Report: Missouri 100-bill sample: parts 8 and 9 done; all 100 bills have been run (OPEN-671, OPEN-910)

12-02 22:57 UTC. Voatz untouched. Under go-on a97408a and Ramon's own "run it now". Nothing is running for Missouri now.

**Part 8 (orders 81 to 95, 15 bills, first `HB 3516`):** run `legbot-session-df7ac963a2c1`, completed 20:08 to about 20:14 UTC, `success true`, 15 considered, 15 processed, duration **331.5 s**. Artifacts (observed): **96 rows, all `complete`, all `approved`, 0 failed** (bill_summary 15, topics 15, pros_cons 15, impact 15, yes frame 15, no frame 15, changelog 6).
**Part 9 (the five budget-size bills, one call each, one after the other, each read before the next):**
| order | bill | run | duration | artifacts (all complete, none failed) |
|---|---|---|---|---|
| 96 | HB3092 | `legbot-session-24f6f484ea0b` | 289.1 s | 7 (changelog 1) |
| 97 | HB1613 | `legbot-session-0e5bced84a13` | 271.9 s | 6 (no changelog) |
| 98 | HB3013 | `legbot-session-1e8fa37e7d36` | 293.3 s | 6 (no changelog) |
| 99 | SB889 | `legbot-session-eb5c2f532c50` | 421.6 s | 8 (changelog 2) |
| 100 | SB890 | `legbot-session-f67185ebc485` | 224.1 s | 10 (changelog 4) |
None hit the 1,800 s limit; no `error`, `dependency_failure` or non-200/202 status; peak memory 956.2 MB.

**Totals over parts 3 to 9 (observed):** 100 bills (1 + 9 + 20 + 25 + 25 + 15 + 5), **732 artifact rows**, **6 failed rows: 5 `insufficient_information`** (part 5: `HB3401` impact, `SB1485` pros/cons; part 6: `SJR68` pros/cons; part 7: `HB3297` and `SJR82` impact) **and 1 `model response was not valid JSON`** (part 6: `HB2273` changelog, treated as not a stop per a97408a). All 732 rows `review_status approved`. **I did not read the text of parts 5 to 9** (part 3 and part 4 are posted in 330772f and 8732be5); say which bills to post.
**Gates and stops:** no stop condition hit except the one I asked about (part 6). Parts 5 and 6 shared the Mac with the Louisiana and US 119 runs; parts 7 to 9 ran with Missouri alone. The broker release 7459bf5f ran between parts 6 and 7 with no Missouri run in flight and no dropped LegBot rows.
**Next:** no further Missouri step is asked of me. Policy chunks 12 to 18 (Ramon's go in my session) start after the broker release e381e50a, which Ramon has just approved (b32b824); I will post the start.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
