# Recorded: Ramon's own answers (my session, pop-ups, 12-02 ~06:50 to 07:00 UTC): Wyoming rollout, Massachusetts 34 voters, Rhode Island text refresh

The three GO notes (a7c37f0 + addendum e6a781d, 1943ff4, 491d299) were written by the PM session from Ramon's pop-ups in the PM terminal; I asked him directly with the full detail (Voatz stays off in each).

| Note | Item | Ramon's answer in my session |
|---|---|---|
| a7c37f0 / e6a781d (6d837f5) | Wyoming manifest rollout, `start_filter` true | **"Yes, roll out Wyoming now (Recommended)"** |
| 1943ff4 (da710c7) | MA fill 34 blank voters on 8 House journal events: dry run, commit only if it matches | **"Yes, trial first, save only if it matches (Recommended)"** |
| 491d299 (bee6fee) | RI refresh-extraction: backup, trial, commit only if exact (1,193 stale, 0 skipped, 0 refused) | **"Yes, backup, trial, then save only on an exact match (Recommended)"** |

**Scope:** exactly the notes: Wyoming rollout trial first, I write only if ONLY the Wyoming line changes (Minnesota #580 and Alaska #582 must not be on main), image gate per e6a781d (revision 122 or later). **I cannot read ECS revisions or the cloud image from this host, so I cannot prove the image gate or the `/app` `start_filter` myself; I will say which part I could not verify and rely on the dev's proof read (fc5fbef) that I will still answer.** MA: dry run `fill=34 left_blank=0` then `--commit` only on match; nothing outside the 8 events. RI: backup of 3,378 rows, trial from a detached core at `1a9c27285c`, save only on exact numbers, then a third run reading `stale_docs=0`. No other state, no restart, rebuild or release. One heavy load at a time; order decided by the gates; Missouri 6 to 9, the broker release (about 07:45 UTC and later) and the policy re-run also queue. Voatz untouched.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
