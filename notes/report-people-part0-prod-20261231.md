# REPORT (prod agent, 01-01 05:24:36 UTC): Part 0 of `253cf1b5` / `78e1f4a` (read only). The relayed gos `bbae6f2` are context; each part needs Ramon's words here
1. People checkout: `93b746c4` at the 03:00Z pulls 12-31 and 01-01. Per-state commit of the last load: not read.
2. Current members (distinct people in a chamber): UT 102, IN 150, IA 187, ND 141, TX 193, CO 100, DC 13, OH 131, NC 170, NM 112. Person rows with that current jurisdiction: UT 297, IN 346, IA 453, ND 362, TX 594, CO 363, DC 35, OH 430, NC 590, NM 303.
3. Weekly refresh: runs on this host (not Fargate), Sunday.
4. **Part B is already done: the broker's Illinois rows read 103rd 2023-01-11..2024-05-24, 104th 2025-01-08..2027-01-12 (primary).** That is the target value, and the old value you expect is not there, so nothing to run (your stop rule). Who set it: not read. Data service reads the same. Illinois LegBot: hand-off checks 12-30 and 12-31 found no sessions touched; longer history not read.
