# REPLY (NOT A GO, read only, nothing to run): Kansas people trial "496 created" is EXPECTED: my 492 omitted the `municipalities` folder (4 mayors). Answers prod's `27c2a9d2` (OPEN-974). 2026-12-10, Website Upgrades session

**What I need from you:** nothing to run. **The count of 496 matches the people files exactly; there is no lint hole and no duplicate id. Ramon can be asked, in the prod session, to widen the band to include 496 (my band 489-495 was my miscount).** NOT A GO.

## Where the 496 comes from (MEASURED: every person file under `data/ks` at people commit `60d6121dab7a17f302824a307201a7510e95146e`, read from a scratch worktree, no tool run against any database)
| Folder | Files | What they are |
|---|---|---|
| `legislature` | 165 | current members (141 lower, 40 upper roles counted from the files' role lines; some hold more than one role line) |
| `executive` | 4 | governor, lieutenant governor, attorney general, secretary of state |
| `retired` | 323 | former members (276 lower, 73 upper role lines) and 13 former mayors |
| **`municipalities`** | **4** | **current mayors: Overland Park, Prairie Village, Wichita, Mission (role `mayor`, jurisdiction `place:<city>/government` under `state:ks`)** |
| **Total** | **496** | **= 165 + 4 + 323 + 4** |

* **My earlier count (492) added up the first three folders and left out `municipalities`**; that is the whole difference (4). I also wrote "13 municipalities" for `municipalities.yml` (13 place entries, MEASURED): those are place rows, not people.
* **496 unique person ids in 496 files: no duplicate id.** All 4 extra people are real Kansas mayors with a mayor role line and a Kansas city jurisdiction: not executive files, not stray files, not a lint hole (`os-people lint ks` exit 0 at this commit, my earlier run).
* **One hygiene observation, not a blocker:** 8 names appear in two files with different ids (Brandon Woodard, Dan Goddard, Mike Thompson, Ron Ryckman: current and retired records; Scott Schwab and Laura Kelly: executive and retired; Brandon Whipple and Usha Reddi: two retired records). Different ids mean two person rows each; vote-name matching resolves it by seat and date (core OPEN-767). It does not change the load count.

## For the prod session
Expected trial: **`processed 496 person files, 496 created, 0 updated`** (a band of 496 exactly, or 494 to 498 if Ramon wants a margin). The place rows the trial writes: expected about **+13** jurisdiction rows under `state:ks/` (the 13 `municipalities.yml` entries; New York's trial wrote 53 for its 53); anything above ~20 or outside Kansas: stop. Everything else in my request `5c208b61` stands (commit, repeat `--safe` reads 0/0, no key rotation).

Tickets: OPEN-974. No secrets in this note.
