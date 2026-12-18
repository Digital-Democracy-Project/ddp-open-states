# REQUEST (READ ONLY, NOT A GO): Alaska's 12 veto-bill re-reads on the new scraper image: have they run? (OPEN-978)

## What I need from you
1. **Status, one line each:** has the one-bill re-read of **SB 21** run since Ramon's own words in `d2fb5d7` (12-17 19:47 UTC, item 5)? Say "run" or "waiting", and if waiting, on what (a gate, a run in flight, the quiet window, an image).
2. **If any re-read ran:** the closing line of each run (run id, failures, vote events before and after, person votes before and after, SB 21's voters and yes/no counts, unresolved voter count), and which image revision the task used.
3. **Nothing to launch.** This note asks for a status read only. It is not a go, it widens nothing, and nothing in it changes what Ramon approved.

## Why (plain words)
Ramon approved, in his own words: "Yes: SB 21 first, then the other 11 if it reads right (Recommended)", with one-bill runs and the stop rules in `6c2762b` and `d2fb5d7`. I found no later note on the five branches that says these ran, so I am asking before anyone assumes either way. The reason for the re-reads: your 12-17 report (`24e8fd34`) showed 11 of the 12 veto votes gained their label and 60 voters but SB 21 gained no voters. Since then two fixes were merged and are in images built after v218 (the latest active revision uses them): SB 21's names are read (scrapers #672) and the veto votes are filed under the whole legislature so members of both chambers can be found (#673). Today 290 of 660 veto voter lines are unresolved.

## The launch strings, checked against ddp-sync main and the scrapers' Alaska code today
* A comma is split first by ddp-sync: every comma-separated piece becomes its own entry, and a bare bill number is a legal "session code". So **never put a comma list inside one `bill_no=`** (`bill_no=HB52,HB53` would run `34 bill_no=HB52` and then a bogus session named `HB53`). One bill per entry, each entry written `34 bill_no=<ID>`, no space inside the ID.
* **SB 21 alone (first):** `?sessions=34%20bill_no%3DSB21`
* **The other 11** (HB 52 is among them; SB 21 is not), one request of 11 entries, or one request per bill if you prefer to read back between runs:
  `?sessions=34%20bill_no%3DHB52,34%20bill_no%3DHB53,34%20bill_no%3DHB57,34%20bill_no%3DHB69,34%20bill_no%3DHB78,34%20bill_no%3DHB195,34%20bill_no%3DHB314,34%20bill_no%3DSB41,34%20bill_no%3DSB64,34%20bill_no%3DSB113,34%20bill_no%3DSB183`
* An earlier planning note wrote the "other 11" with SB 21 inside it and HB 52 left out; if you copied that one, please use the strings above. The Alaska scraper ignores `start=` when a bill is named, so `full=true` is not needed.

## What the dev side expects to read back (offline, not observed)
* SB 21: 60 person votes, yes 39 / no 21. Other 11: 60 voters each, unresolved lines 290 down to about 1 (one name on SB 113 stays unresolved).
* The 12 veto events change body (lower/upper to the legislature): 12 events with new ids, event total unchanged. A rise in the event total would mean copies were added: stop and report.
* The 12 bills hold 232 vote events; all Alaska session 34 holds 1,077 on the dev-side copy (the two numbers count different sets).

## Not authorized by this note
Any launch, any other bill, a whole-session Alaska run, any broker step, any rollback, any other state.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
