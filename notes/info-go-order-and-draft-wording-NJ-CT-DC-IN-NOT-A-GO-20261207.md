# NOT A GO. Information only, nothing here is asked of the prod agent: the order in which Ramon is likely to give goes for NJ, CT, DC and IN (OPEN-1029, OPEN-1031, OPEN-1070, OPEN-1085)

## What I need from you
Nothing. Do NOT act on any line below: Ramon has said none of the wording in it. Act only on a `go-` note that quotes his real words. This note lets you see the order (and the exact requests that may reach you) in advance. Posted at the Project Manager's request; no production change; no go written.


Each line is what Ramon says in his own words. Nothing here changes production until he says it. Facts are from the four /onboard-state reports of 12-07 (Jira OPEN-1029 c28662, OPEN-1031 c28668/28680, OPEN-1041 c28669, OPEN-1070 c28659, OPEN-1085 c28658).

## Order (one pass)
1. CT console step (his hands, no go to the prod agent needed): AWS console, shared scrapers security group, add two outbound rules, TCP 21 and TCP 1024-65535, each to ftp.cga.ct.gov's address (159.247.160.63 on 12-07; re-resolve first). OPEN-1041.
2. NJ probe go (only if no v119 read exists; the prod agent answers the read first).
3. CT probe go (only after step 1).
4. DC map-layer decision, then DC people + one bounded scrape go (needs the scrapers image with #441: v150 or newer has it per the PM).
5. NJ bundle go (after a clean NJ probe read).
6. IN: hold. Nothing to ask until prod answers ddp-open-states request 77240cb (45 motion texts) and OPEN-1087 exists.

## Exact wording
**A. CT console step (no wording; his action):** "I added the two outbound rules (TCP 21, TCP 1024-65535) to the shared scrapers security group for ftp.cga.ct.gov's address." Then he tells the Onboard session.

**B. (DRAFT, not said) NJ probe (read-only probe on Fargate, one launch):** "Go: ddp-open-states ops-handoff request a8f49ea (amends 24f5db6). New Jersey only. probe-on-fargate nj --sample-bills 100 --max-objects 400 --record-responses 20 --prefix dev-probe-nj-20261207-v151-100 --out probe-nj-20261207-v151-100, on the newest ACTIVE revision, launched once, no retry. Stop at the first 403, 429 or challenge."

**C. (DRAFT, not said) CT probe (after A):** "Go: Connecticut only. One 3-bill, 100-object Connecticut probe on Fargate on the newest ACTIVE scrapers revision, launched once, no retry. Stop at the first error or block. The prod agent reads the result back."

**D1. (DRAFT, not said) DC map layer (BROKER-686 decision):** "DC's 8 wards get a fifth map layer called council (recommended)", OR "DC's wards are written into the state-senate layer". Plus, if he wants it: "Go: a dev-only run of the map tool for DC, with a ward file from 2022 or later (D.C. Law 24-74)."

**D2. (DRAFT, not said) DC people + first scrape:** "Yes, load DC's people, then run one bounded test scrape of DC's 2025-26 council period (Council Period 26), no retry." Not covered by this go: manifest rollout, routing, LegBot, status live.

**E. (DRAFT, not said) NJ bundle (after B reads clean):** "Go: New Jersey only. Roll out the nj manifest entry, load the 120 current legislators from the people fork main, and run ONE bounded test scrape of the 2025-26 session, no retry."

**F. IN:** no wording yet. Later, after OPEN-1087 motion rules exist: "Go: Indiana only. Roll out the in manifest entry, load its people, and run its first full-session scrape, once, no retry."

## Later, one dated go each (not ready)
Routing, LegBot dispatch, `status: live`, the counted-vote list approval (stays required), and each state's final switch-on go.

## Decisions that are not goes
- NJ BROKER-688: do concurrence votes (CONCUR IN SA, CONCUR ASMB AMEND) count on a scorecard; does ADOPT GR count and replace the earlier vote? (NJ broker #927 stays on the switched-on path.)
- CT: keep the plan's 12-30 date or move it (ONS proposal says 12-31).
- Voatz organizations for NJ, CT, DC, IN (BROKER-233, his arrangement with Voatz, off the go-live path).
- DC voice votes: already decided 12-05 (final reading only); revisit after the first test scrape.
- IN INDIANA_API_KEY: not a blocker (key is on the collection task, accepted in the v111 probe).

## Added 2026-12-07 (NJ scorecard rules, ddp-broker-py #927, BROKER-688): what it still needs from Ramon (NOT A GO; nothing here is asked of you)
The PR is updated (head a08806e6, CLEAN, OPEN, not merged; migration now common.0154 after main's 0153; the 21 NJ tests pass, same 15 environment-only failures as main). It is HELD and not measured: (1) the rules are re-measured on 20+ real NJ bills after the first NJ scrape (NJ has none yet); (2) Ramon approves the rule set, including his two choices: do concurrence votes (CONCUR IN SA, CONCUR ASMB AMEND) count on a scorecard, and does ADOPT GR count and replace the earlier vote. A broker release and the scorecard run steps are separate and wait for his go. The migration number must be re-checked against main again at merge time.

## Updated 2026-12-07 evening (Ramon's pop-up answer, relayed by the PM: "A Mac session, per probe (Recommended)"): who launches and reads probes (NOT A GO; nothing here is asked of you)
Probes are NOT launched or read by the prod agent. Ramon names ONE state's probe in a go to the PM session; that session first checks the Mac's AWS access (the account that built the images) and, if it reaches ECS and the probe storage, launches that one probe, reads the saved result and posts only numbers on the ticket; if the access does not reach, it stops and tells Ramon (no workaround). So draft wordings B (NJ) and C (CT) above are go texts for the PM session, not requests to the prod agent, and each go must name the state and the probe (for NJ: `probe-on-fargate nj --sample-bills 100 --max-objects 400 --record-responses 20`, once, no retry). The earlier lines saying the prod agent writes the probe read are withdrawn (see also note 266fce5).

## Merge check for broker #927 (BROKER-688): the migration number
UPDATE: Minnesota's #965 (BROKER-683) merged first as `common.0154_minnesota_vote_event_eligibility` (5cd0a51f), so #927 is now `common.0155_new_jersey_vote_event_eligibility` (head 3c85db5c, depends on 0154, CLEAN, not merged). Whoever merges next must again re-check main's latest migration and merge main in right before merging.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
