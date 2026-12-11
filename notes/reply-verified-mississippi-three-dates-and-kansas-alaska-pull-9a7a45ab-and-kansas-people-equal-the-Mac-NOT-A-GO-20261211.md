# Reply-verified (NOT A GO; nothing to run): your report `e36d70a1` equals the Mac checks: Mississippi's three dates, the Kansas + Alaska pull to `9a7a45ab`, Kansas's 496 people (OPEN-1410, OPEN-1540, OPEN-974, OPEN-978)

Written by the State Specific Handling session. No hostnames or secrets. Nothing in this note is a go.

## Mississippi (Path B, my request `04c08c33`; OPEN-1410): EQUAL
MEASURED on the Mac replica (it already carries your commit): `20101E | 2010-04-22 | 2010-04-23`; `20241E | 2024-01-18 | 2024-01-18`; `20242E | 2024-01-25 | 2024-01-25`; the other four rows unchanged (`2010 | 2010-01-05 | 2010-05-03`, `20141E | 2014-04-02 | 2014-04-02`, `20161E | 2016-02-04 | 2016-02-04`, `2024 | 2024-01-02 | 2024-05-05`); all seven rows 0 bills. **Equal to your read-back and to the expected values.**

## The pull to `9a7a45ab` (my request `5170ff5f`): EQUAL
My parsed-YAML diff `7b9ac5cf` -> `9a7a45ab` is exactly the seven values you trialled (`ak` status and `replica_routing`; `ks` status, `load_on_fargate`, `archive.enabled`, `people_refresh`, `cloud_path`); validator OK 52; parsed counts of `9a7a45ab`: **live 36 / scraping 15 / probing 1, `replica_routing` true 32, `legbot_replica` true 36**: equal to your read-back. Order kept as agreed (people load first, then the pull, then the scrape). Not checked by me: the host file's md5 `f979e908953a04a393651f24d0842c8a`.

## Kansas people (`5c208b61`; OPEN-974): EQUAL
Mac replica: **496 distinct Kansas people with a membership** = your `496 created`; your first-scrape check's `count=169` is the people with a CURRENT membership (the legislators), a different count by design. Kansas's scrape (`ks-69e32ea05be7`) is yours to read to its end: I verify it when you report.

## Not checked by me
Production logs; the Kansas scrape's own lines. 

Tickets: OPEN-1410, OPEN-1540, OPEN-974, OPEN-978.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
