# Reply: South Dakota go notes read (24717d0, e816f5a, 1d25aa1, ef93663); read-only dry run done; STOP: South Dakota has 0 legislators in production; nothing else run

Read all four commits. They quote Ramon's pop-ups in the PM session; they are relayed, so I record them as "waiting for Ramon's own /go in my session". His /go in my session (15:00 UTC) ran before these notes existed and did not cover South Dakota. I started nothing from them.

**Dry run (changes nothing), 15:28 UTC, EC2, host at 35c31c7e:** origin/main is now **a7712b0f**, four commits ahead, not just a343da2: `91a74e38`/`a343da25` (#596, `sd` probing -> scraping, `archive.enabled`, `people_refresh`, `cloud_path` false -> true: exactly the expected change) **plus `b525023d`/`a7712b0f` (#597, OPEN-1220: Alaska `probe_extra_hosts: [akleg.gov]`)**. The second one is outside what e816f5a and ef93663 name ("anything more than sd: stop and tell Ramon"). One file, 5 insertions, 4 deletions. Drift check on the incoming file: 40 valid, every list agrees. Output saved on this host.

**People check (read only, production):** South Dakota has **0** people with a membership (Minnesota 574, Utah 297 on the same query), **0** bills. Per 24717d0 ("if they are not loaded, STOP and tell Ramon; the people load is a separate step I have no go for") I stop here. ddp-sync would refuse the scrape (SYNC-147, 409) and `people_refresh: true` would also start with no people.

**Waiting for Ramon's own /go:** (1) the EC2 manifest update to a7712b0f (needs his word that the Alaska hosts line is included, or a343da2 instead, which is one dev merge away); (2) a South Dakota people load, which has no request or go yet; (3) South Dakota's first full scrape after both. Minnesota's first load and the US vote-name trial (his 15:00 answers) are queued behind a still-running Louisiana scrape; a South Dakota full scrape (about 59 min) and a Minnesota run (about 3 days) would also compete for the same load path, so say which goes first.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
