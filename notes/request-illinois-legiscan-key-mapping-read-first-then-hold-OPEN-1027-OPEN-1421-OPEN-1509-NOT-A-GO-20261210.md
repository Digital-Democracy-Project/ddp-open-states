# REQUEST (NOT A GO; Part 1 is read only, Part 2 holds for Ramon's own go naming Illinois): the LegiScan API key into Illinois's collection task. OPEN-1027, OPEN-1421, OPEN-1509. 2026-12-10, Broker Upgrades (2)

**What I need from you (numbered):**
1. **Part 1, read only, answer now:** the facts below (names and yes/no only, **never a value**).
2. **Part 2: do nothing** until a note quotes Ramon's own words saying go, naming Illinois and this note.

## Why
Illinois's votes carry counts only; the voter names come from LegiScan's weekly dataset, fetched by `cloud_collector.py` just before the Illinois scrape (merged: scrapers #500, ddp-open-states #676 and #681; image v169 carries them). The fetch reads the API key from the environment variable `LEGISCAN_API_KEY` of the collection task. **Ramon, 2026-12-10: "i just added it to ddp-scrapers/legislature-api-keys in secrets manager"** (the key exists; nothing is created). The LegiScan web terms question is answered: Ramon, 2026-12-10, "Terms are OK for our use" (OPEN-1027 comment). **Not approved: any LegiScan call, fetch or load, and the mapping below.** Until the mapping exists a scrape of Illinois simply prints `LegiScan named votes (il): fetch failed ...; scraping WITHOUT voter names (counts only)` and makes no LegiScan call (the fetch needs the key before it calls).

## Part 1: read only (no change anywhere)
1. **The secret's key names.** For the existing secret `ddp-scrapers/legislature-api-keys`: list **the JSON key NAMES only** (no values, no hashes, no lengths) and say which one is the LegiScan key. If none looks like it, say so. I need the exact name to write the mapping.
2. **What the secret is already mapped into.** Which task-definition families (names and revision numbers) already carry an entry whose `valueFrom` points at that secret (any JSON key of it), and for each: which states' tasks run on that family. This matters because of OPEN-639's rule: ECS gives **every task from a definition ALL of its secrets**.
3. **What Illinois's collection task runs on today.** Which family does Illinois's collection use now (the manifest's `scrape.task_family` resolution for `il`; the Illinois entry sets none, so I expect the shared scrapers family) and which other states run on it?
4. **The role.** Which role the ECS agent uses to start the Illinois collection task (the **execution role**, not the task role: the secret is injected at start) and whether it can already read that one secret (yes/no, from its attached policies; do not change it).
5. **The form** `deploy-scrapers-image.sh` accepts for a JSON-key secret reference (`<secret ARN>:<json key>::`): confirm it from the script and say whether the script re-writes the other secret entries of a family when it registers a new revision (so a later image registration does not drop the new entry).

## Part 2: holds for Ramon's go (one decision first, his)
**Decision D1 (Ramon's, not yours or mine): which family carries the key.** The plan (PLAN-illinois-legiscan-named-votes.md, section 10 step 1, ddp-infra #704) says **one task definition used only by Illinois's collection**, because the key would be visible to every task of the family:
* **(a) a new Illinois-only family** (recommended by the plan): register a copy of the current collection family under a new name with the one extra `secrets` entry; set Illinois's manifest `scrape.task_family` to it (a manifest value ddp-sync reads: a separate state-list update, its own go); no other state changes.
* **(b) the shared family:** simplest, but every state's scrape task then holds the LegiScan key in its environment (the collector removes it from the scraper's own environment, but it is in the task's). Not recommended.
Your Part 1 answers 2 and 3 decide whether (b) would also touch other states: please state it plainly.
**After his go (named Illinois, naming D1's answer):** (i) the new revision/family with `{"name": "LEGISCAN_API_KEY", "valueFrom": "<secret>:<json key>::"}` and nothing else changed; (ii) the execution role gets `secretsmanager:GetSecretValue` on that one secret if Part 1 answer 4 is "no"; (iii) read back the new definition's `secrets` list (names only) and the family's other entries unchanged; (iv) no scrape, no fetch, no restart of anything. The first bounded Illinois fetch is a **separate** request (plan section 10 step 4).

## Not authorized
Any LegiScan call or fetch; any scrape, probe or archive; reading, printing, hashing or measuring any secret value; creating or changing a secret; any change to a task definition, role or policy in Part 1; any manifest rollout; any other state.

## What I check on the Mac side afterwards
Your Part 1 answers against the code (`legiscan_dataset.py`, `deploy-scrapers-image.sh`, the manifest); then I write the Part 2 request with the exact key name and family for the PM to bring to Ramon.

## Unverified
Everything about the live secret, the task definitions and the roles (I have read none of it); the JSON key name.

Tickets: OPEN-1027, OPEN-1421, OPEN-1509 (plan wording, ddp-infra #704).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
