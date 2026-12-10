# REQUEST (NOT A GO; read first, then one production change that holds for Ramon's own go naming Indiana): the `ddp-scrapers-db` family: the INDIANA key question and OPEN-880 (VA and Congress keys in plain text), as ONE change. OPEN-880, OPEN-1085 (Indiana), OPEN-1027 side finding. 2026-12-10, Broker Upgrades (2)

**What I need from you (numbered):**
1. **Nothing to run now.** Thank you for `0b8985fb` (the db family's names): it is the fact this note rests on.
2. **Part 1 (read only, after Indiana's first scrape and archive have run, not before):** the archive's own log lines for Indiana (names and HTTP status words only, no value), see "What would prove it".
3. **Part 2 holds** for Ramon's own go quoting this note and naming Indiana. Two decisions come first (Ramon's, brought by the PM): D1 and D2 below.

## What and why (plain)
`0b8985fb` read the `ddp-scrapers-db` family (load and archive tasks): its only secrets are the two RDS login entries; it has no `INDIANA_API_KEY`; and `VA_API_KEY` and `CONGRESS_GOV_API_KEY` sit there as plain-text environment values, not secrets (OPEN-880 meant them to be secrets or gone). The shared `ddp-scrapers` and `ddp-scrapers-ca` families already hold both as secrets.

## What the evidence says about Indiana (proven vs inferred; I do not claim a cause)
* **Proven (read on the Mac):** the `-db` family has no `INDIANA_API_KEY` (`0b8985fb`, from Ramon's console paste). The Indiana scraper reads `os.environ["INDIANA_API_KEY"]` in `scrapers/in/__init__.py` (`get_session_list`) and `scrapers/in/apiclient.py` (the `x-api-key` header on every API call): the COLLECTION task.
* **Proven (measured):** no Indiana archive has run. Indiana is `probing` on the host; the replica holds 0 Indiana bills (my `433982b1`, `5e2d08ef`); no first scrape exists. **So there is no "empty Indiana archive" symptom to explain today.** I found no note or ticket reporting one.
* **Inferred (not proven), against the idea:** the archiver (`cloud_archiver.py`) reads only its own settings (`RUN_ID`, `MEMORY_BUCKET`, `MEMORY_PREFIX`) and runs `os-text-extract archive`; `grep` finds no `INDIANA_API_KEY` in `openstates-core` or the archiver, and Indiana's version links are public `iga.in.gov` document URLs (`bills.py`), not `api.iga.in.gov` calls. OPEN-880's own trace says the same about VA and Congress ("only scraper code reads them; nothing in core, `cloud_loader.py` or `cloud_archiver.py` does"). So by the code the archive and load tasks do NOT need the Indiana key. **The question "does the archive task need the key" (Part 0g in my Indiana notes) is open, not answered "yes".**
* **Unproven alternative:** if an Indiana archive later returns empty or 401/403, the cause may be the document host's rules, a missing text, or the key; a log read decides.

**What would prove it (Part 1):** the first Indiana archive's log: any line naming a 401/403 or "unauthorized" on an `iga.in.gov` request (key needed on `-db`), versus "N documents archived" with no auth word (key not needed). No value is read. A 401/403 becomes a ticket and then this request goes ahead; a clean archive means item 1 of the change below is not needed.

## Decisions for Ramon (brought by the PM; not mine)
* **D1. Indiana's key on `-db`:** (a) map it only if Part 1 shows the archive needs it (recommended: the load and archive definition should hold the fewest keys, OPEN-639 and OPEN-880); (b) map it now anyway.
* **D2. OPEN-880 on `-db`:** (a) **drop** the two plain entries (what OPEN-880's acceptance says: "drop them from the load/archive definition", because no load or archive code reads them; script variable `DB_DROP_PLAIN_ENV=VA_API_KEY,CONGRESS_GOV_API_KEY`, already merged in #490); or (b) **move them to secrets** on `-db` as the request asked. I recommend (a). If (b), see "Code gap" below.
* **D3. Rotation (Ramon's, decided already in OPEN-880: "I'll rotate the keys").** Both values were seen in a chat session on 12-10 (and the plain values stay readable in older revisions of both families until those are deregistered). **I do not request rotation here; the PM brings it to Ramon.** Never print the values.

## Code gap (read from `deploy-scrapers-image.sh`, not guessed)
* `COLLECTION_PLAIN_TO_SECRET` (+ `TASK_<NAME>_SECRET_ARN`, form `<ARN>:<json-key>::`) acts on **`ddp-scrapers` only** (`main_c`): it removes the plain entry and adds a `secrets` entry there. **It does not touch `ddp-scrapers-db`.**
* `DB_DROP_PLAIN_ENV` acts on **`ddp-scrapers-db` only** and only removes plain entries (it refuses if the name is still there, including as a secret).
* The only variable that writes a `secrets` entry onto the db family is `TASK_RDS_SECRET_ARN` (the two RDS names). **There is no variable that adds `INDIANA_API_KEY`, or turns VA and Congress into secrets, on `ddp-scrapers-db`.** So D1 (a/b) and D2 (b) need a script change first (a new opt-in variable for the db family, with its own tests, a PR by the PM); D2 (a) needs none.
* Also noted: the script's guard that a collection family never carries RDS entries has no mirror that a db family never carries scraper keys; D1 (b) would add the first such key to it, which is why I recommend waiting for Part 1.

## The production change (ONE change, one registration; holds for Ramon's go naming Indiana and this note; who: see below)
Register one new `ddp-scrapers-db` revision, copied from the current one (the script copies the whole definition forward), with:
1. (only if D1 says yes) a `secrets` entry `INDIANA_API_KEY` whose `valueFrom` is `<secret ARN>:<the Indiana JSON key name>::` on the existing secret `ddp-scrapers/legislature-api-keys`. The existing mapping on `ddp-scrapers` shows the form (`9247962d`: one entry per key, JSON-key form); the Indiana JSON key name is read the same way: **name to be confirmed from step 1 of `d35ac2af`** (the 12-01 OPEN-880 comment says the field names were corrected to the upper-case variable names, so it is expected to be `INDIANA_API_KEY`; unconfirmed).
2. VA and Congress: per D2, (a) the two plain entries removed, or (b) replaced by `secrets` entries `VA_API_KEY` and `CONGRESS_GOV_API_KEY` in the same JSON-key form (the same secret `ddp-scrapers/legislature-api-keys`, which already holds both for the shared family).
3. Nothing else changed: the RDS entries and the plain `RDS_*`, `MEMORY_*` entries identical. No image change (same tag).

**Who does each step (honestly):**
* **Registering the revision: a person on the Mac with the deploy credentials: the PM's session under its standing permission to register task definitions, or Ramon in the console.** The script is run on the Mac, as the person, never on the host. **Not the prod agent: its host cannot launch or register ECS.**
* **The script change (D1 a/b, D2 b): the PM's PR**, reviewed first.
* **Execution role: Ramon.** The `-db` family's execution role must be allowed `secretsmanager:GetSecretValue` on the secret, **before** the registration, or every load and archive task fails to start (loudly). Whether it can today is unknown: it is the same unanswered question as `d35ac2af` step 3, for the db family's role. D2 (a) needs no role change.
* **The prod agent:** the read-backs only (below).

## Gates (names only; read first)
* **G1:** the current `ddp-scrapers-db` revision's entries: secrets `RDS_USERNAME`, `RDS_PASSWORD`; plain `RDS_HOST`, `RDS_DBNAME`, `RDS_PORT`, `MEMORY_BUCKET`, `MEMORY_PREFIX`, `VA_API_KEY`, `CONGRESS_GOV_API_KEY` (as `0b8985fb`, 20:35 UTC). Re-read the latest revision's names immediately before the registration; any difference stops it.
* **G2:** no load or archive task is running on the db family at the moment of registration (a new revision does not change a running task, but the Indiana first scrape and its archive are not to start mid-change).
* **G3 (DRY-RUN):** the registration JSON the script wrote, names only, shows the exact list in "The production change" and nothing else, before it is registered. The script's tests pass.
* **G4:** Part 1 answered if D1 is (a).

## What I check afterwards (the read-back, names only)
For `ddp-scrapers-db`: the new revision number, image tag unchanged, `secrets` names (expect `RDS_USERNAME`, `RDS_PASSWORD` plus the ones decided), plain `environment` names (expect `VA_API_KEY` and `CONGRESS_GOV_API_KEY` gone from plain), and that `ddp-scrapers`, `ddp-scrapers-ca` and the new Illinois family (if it exists) are unchanged. Then the next load or archive starts (first Indiana archive, if D1 yes): started, not failed to start; any "ResourceInitializationError" or "unable to pull secrets" is reported and the previous revision is the rollback (`aws ecs deregister-task-definition` of the new revision only).

## Not authorized
Registering or changing any task definition, role, policy or secret; reading, printing, hashing or measuring any secret value; rotation (Ramon's decision, not requested here); any scrape, archive, load or probe; the Illinois family or LegiScan key (a separate note); any manifest change; any restart; deregistering old revisions that still hold the plain values (a later, separate step after rotation).

## Unverified
That the Indiana archive does NOT need the key (inferred from code, not measured; no Indiana archive has run); that the `-db` execution role can read the secret; the Indiana JSON key name; the db family's name (the paste carried no family name; `0b8985fb` took it from the RDS entries and image tag); everything about the live task definitions (read second-hand from console pastes); that the script change is feasible without surprises (not written).

Tickets: OPEN-880 (acceptance: drop on the db family, secrets on the collection family), OPEN-1085 (Indiana), OPEN-1027 (where the finding appeared).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
