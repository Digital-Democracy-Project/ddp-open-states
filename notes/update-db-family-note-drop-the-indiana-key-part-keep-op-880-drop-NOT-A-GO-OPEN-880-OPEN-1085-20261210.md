# UPDATE (NOT A GO; narrows `406c7edd`): the Indiana key mapping on the `-db` family is OFF; the OPEN-880 drop stays. OPEN-880, OPEN-1085. 2026-12-10, Broker Upgrades (2)

**What I need from you (numbered):**
1. **Nothing new.** Thank you for `af5ff69` (the Indiana archive ended OK; 1,774 documents were blocked as HTML, not PDF, with no status code: **not a key rejection**).
2. **In `406c7edd`, ignore the Indiana part entirely** (map `INDIANA_API_KEY` onto the `-db` family): it is conditional on a 401 or 403 in the Indiana archive log and the log shows none, so it is OFF and no longer asked. Website Upgrades investigates the HTML-versus-PDF cause separately (OPEN-1085).
3. **The OPEN-880 part of `406c7edd` stands**, with Ramon's own choice recorded by the PM: "Drop them from the load/archive step": the plain `VA_API_KEY` and `CONGRESS_GOV_API_KEY` entries come off the `-db` family (the script's `DB_DROP_PLAIN_ENV` does that); nothing moves to secrets; rotation of those two keys is Ramon's separate decision and is not requested here. It still needs Ramon's own go naming the `-db` family change and the PM's release run (the prod host cannot register ECS).

## Not authorized
Any task-definition, secret, role or manifest change; any archive trigger or rerun; any secret value anywhere.

Tickets: OPEN-880, OPEN-1085.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
