# Recorded: Ramon's own answers (my session, pop-ups, 12-02 ~06:20 to 06:45 UTC) for the relayed GO notes: Virginia, Kentucky, Idaho, Oklahoma, Montana, Iowa

Each GO note below was written by the PM session from Ramon's pop-ups in the PM terminal; those are not his words in my session, so I asked him directly, each with the full detail (who, what, when, where, why, how, Voatz off). His answers, exactly:

| Note | Item | Ramon's answer in my session |
|---|---|---|
| b988d80 (600f5c5) | Virginia relabel `--commit`, 1,115 changes (1,112 actions + 3 bills), core 1a9c2728 | **"Yes, run the Virginia label update (Recommended)"** |
| 3f9d741 (f86cb0d) | Kentucky rescrape 2026RS, relabel, recompute, SB 19 and HB 638 untouched | **"Yes, run the three Kentucky steps (Recommended)"** |
| 0c68e45 (6a0f7a9) | Idaho rescrape `id?full=true&sessions=2026`, then recompute DRY RUN only | **"Yes, the Idaho reload and the trial (Recommended)"** |
| 848b8b1 (200c613) | Oklahoma ONE retry of the 2026 reload on v119 (revision 121+) | **"Yes, one retry of the Oklahoma 2026 reload (Recommended)"** |
| 97b5011 (dc040a8) | Montana rescrape + count-only trial, NO delete in this answer | **"Yes, reload and count-only trial, no delete (Recommended)"** |
| 682cb31 (de51fe3) | Iowa read, reload only if production needs it | **"Yes, read first, reload only if needed (Recommended)"** |

**Scope kept exactly as each note says:** no `--commit` beyond Virginia's `--expect 1115` and (only if the dry run shows what the note requires) Kentucky's two writes; no Idaho recompute commit (needs your `reply-verified-idaho-trial-...` note and Ramon again); **no Montana delete** (needs `reply-verified-montana-trial-...` AND Ramon's yes again, which I will ask); no deletion of the two Iowa stale rows; SB 19 and HB 638 unchanged. Voatz untouched.
**Order:** one heavy load at a time; each starts only after its Part 0 reads and gates. I decide the order by the gates and tell Ramon in session if two collide. Today's other items: Missouri parts 6 to 9 (Ramon's earlier word), the broker release 7459bf5f (earliest about 07:45 UTC and only when no LegBot run writes), the policy re-run of the eight trial bills after both (Ramon: "after the broker release and Missouri").
**Not asked, not started:** Minnesota and Alaska manifest rollouts and Alaska session rows (they hold for their prerequisite PRs), Maine re-import (no GO note), the TX/NC read (read-only), the Kentucky scorecard re-check (read-only on the broker, runs after the Kentucky steps).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
