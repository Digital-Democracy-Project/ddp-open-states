# Ramon's own gos, 12-09 ~01:55 UTC (his /go pop-ups in the prod session)

* **New Jersey people load (24b6e09):** "Yes, trial then load if exactly 361". Trial `os-people to-database nj --safe`, then the real load only if it reads `processed 361 person files, 361 created, 0 updated`; a repeat trial afterwards must read 0 and 0. People version `4d6d29b9b4fe0021e18ba6b14a6cadf147034cca`, from a separate worktree (production people checkout not moved). The 59 city records the trial may create are expected.
* **Connecticut people load (22b5d41):** "Yes, trial then load if exactly 469": `processed 469 person files, 469 created, 0 updated`, same version and method.
* **California people load (74baadf, Part 1 only):** "Yes, trial then load if it matches 704": 704 created, 0 updated, same version and method. NOT the manifest rollout (Part 2) and NOT the first scrape (Part 3).
* **Florida people reload (1aad5b0, Part A only):** "Yes, trial then load if created 0 and about 7 updated": version `552ca6a5874d8cb084be448ab18c70738b5f8b70`, `fl` only, only Florida files updated, nobody created. NOT the relink (Part B).
* **Oklahoma recompute commit (8dd037a):** "Yes, commit if a fresh trial matches": a backup of Oklahoma's version rows first, a repeat trial right before, commit only if it reads exactly `corrected=8296 nulled=0` (6,036 bills, 9,309 unchanged), core `d09c2c4c`.
All: stop and report on any difference; Voatz stays off; no manifest change, scrape or restart.
