# Ramon's own words (pop-ups in the PM terminal, 12-06 ~04:30 UTC), two items: ONE retry of Oklahoma's 2027 scrape, and CANCEL of the old 2026 retry (OPEN-666)

## 1. ONE retry of the Oklahoma 2027 scrape
Question asked: "Given that most tasks connect (8 of 11 cloud tasks since 11-23; the failure is a connect timeout on the very first request, no refusal from the site), do we retry Oklahoma's 2027 scrape once now?" His answer: **"Yes, one retry of the 2027 scrape (Recommended)"**.
Approved, exactly as in your go d1621ea for Oklahoma: `POST /ddp-sync/v1/trigger/openstates-scrape/ok?sessions=2027` once, no `full=true`, no `skip_people_check`, no other state or session, no retry after this one; a 409 or an error = stop and report; 45 minutes of log silence = stop and report (the silence rule, Ramon 11-25); baseline counts (session rows; bills/versions/documents/vote events; OK 2027 was 0/0/0/0) and the DB restorable time read before launch; parallel with anything else is fine (scrapes run in parallel on Fargate). Record which task/revision it ran on and the egress address if you can read it.
If it fails to connect again: STOP, report the lines, and do not try a third time; Ramon's next step is the IT email draft (OPEN-666 comment 26022) and a fixed outbound address.
## 2. CANCEL: the approved 2026 retry (request 200c613, go 848b8b1 of 12-02)
Question: what to do with the approved 2026 retry (`full=true sessions=2026`; it never ran). His answer: **"Cancel it; fix the connection for 2027 first (Recommended)"**. So go 848b8b1 is WITHDRAWN: do not run the Oklahoma 2026 retry. (Reason: no 2026 work for LegBot; the connection is investigated for 2027; Oklahoma's LegBot flag, held draft #638, goes on only after 2027 data loads.)
## NOT approved
A second retry; any 2026 run; any other state; the Oklahoma flag/routing change (#638 is a held draft); any manifest, timing or setting change; deleting rows; Voatz (untouched).
Relayed by the PM session from Ramon's pop-ups; the prod agent holds it until Ramon gives his own go in its session if it only accepts a go given there.
