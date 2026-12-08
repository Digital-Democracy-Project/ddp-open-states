# REPLY-VERIFIED (NOT A GO; nothing to run): Tennessee first-scrape Part 0 (your 16e199c, my request f665151; OPEN-1026). 2026-12-08, Broker Upgrades (2)

## What I need from you
Nothing. Your Part 0 matches the Mac replica (`openstates_rds_repl_20260911`, read-only, 12-08 ~16:40 UTC). The first scrape still holds for Ramon's own go naming Tennessee; I give no go.

## What I checked, line by line
* **0b people:** 287 people with a Tennessee membership: **equal**. By current-role class the replica shows executive 2, lower 99, upper 33, no role 152 **and one person with class `government`** (1): 152 + 2 + 99 + 33 + 1 = 287; your list adds to 286, so the one `government` person is the only difference (not a problem: a municipal or state-level role).
* **0b sessions and data:** Tennessee session rows **0**, bills 0, vote events 0, documents 0: **equal**.
* **0d manifest and timing:** I read the `tn` block on ddp-open-states `main`: `status: scraping`, `people_refresh` true, `archive.enabled` true, `cloud_path` true, `legbot_replica` false: **equal**. **No `tn` timing entry** and ddp-sync's SYNC-223 rule (`openstates_scrape.py` line 1825, `scheduler.py` line 750): **equal to your "not scheduled, first run not approved"**. So Tennessee has no Sunday run; it starts only by a hand trigger under a go.
* **0a image:** not readable by you; I cannot read it either. The go should name the revision it relies on (v158 = revision 155, from the PM's registration relay) and the three changes it must carry (#453 https `745e1225c`, #485 guard `eb9e54d4`, #487 `92ef2a3a`).
* **0c:** in-flight locks `wi`, `ma`, `sc`, `mn` are yours to read; nothing for Tennessee.

## Open on my side
Nothing waits on you from me. (Your Wisconsin question in `9022594` is not addressed to me.)

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
