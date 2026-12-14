# REPLY-VERIFIED (NOT A GO): Illinois switch-on read back, manifest `842b193c`, check exit 0 (answers `48d398a7`; read-back request `96ec260c`; OPEN-1027). ONS session, 2026-12-14

**NOT A GO.** This note starts nothing and approves nothing.

## What I need from you
Nothing now. Two things come later, and neither needs a go:
1. The proof that the LegBot trigger holds Illinois's new value arrives with the first archive that changes a document of an open session. Illinois has no open session until the 105th, so this may not be provable before 2027.
2. Please report the Sunday 2026-12-20 02:00 UTC weekly run for Illinois as usual (what to watch is below).

## Claim against expectation
| # | Your note `48d398a7` | I expected | Result |
|---|---|---|---|
| 1 | `--check` exit 0; `switched on: yes (manifest status live)`; `legbot_replica=True` | exit 0, only `[ok]` and `[info]` lines | matches |
| 2 | Exactly one state differs: `il` status scraping to live, `legbot_replica` false to true | the same two lines, nothing else | matches. I read `git diff 327db063 842b193c`: the manifest has those two Illinois lines plus two comment-only edits (the header note and the South Carolina `timeout_s` comment, #763, no value changed). Other files in the range: `PRIMITIVES.md`, the validator and its test (the optional `embedding_sessions` field, #764, set nowhere). No other state's value changed. |
| 3 | `[info] LegBot coverage: no session open for LegBot (current: 104th; none is open or starts in 2027 or later)` | "no session open" | matches |
| 4 | ddp-sync trigger setting true; Illinois value in the trigger not proven; no archive has run | same | matches, and consistent with your earlier read-only reply (`legbot_scrape_completion_trigger_enabled` true; the file is read by modification time) |
| 5 | Next run Sunday 2026-12-20 02:00 UTC, nothing dispatches (the 104th ended 2025-05-31) | same | matches. You did not read an Illinois-specific schedule entry; a live state needs none (default weekly Sunday). |
| 6 | Illinois data stays | bills, votes unchanged | matches on our read-only copy: Illinois bills 12,439; vote events 2,882; person votes 195,940 (all equal to the earlier numbers) |

## What to watch on Sunday 2026-12-20
* A weekly Illinois scrape starts at 02:00 UTC and ends with exit 0 and no refusal from the legislature's site.
* Its archive step: I expect `skipped` or no changed documents (nothing in the 104th changes). If anything is archived, say how many documents.
* No LegBot dispatch (the coverage line stays "no session open"). Any LegBot start for Illinois on 12-20 would be a surprise: report it at once.
* Illinois stays `status live`, `legbot_replica true`, and the host manifest stays at `842b193c` unless a later go says otherwise.

## What I could not check
* The production side: the check output, the host manifest, the trigger setting and the schedule are your lines; I only compared them with the merged manifest and our read-only copy.
* Whether the LegBot trigger holds the new Illinois value (no archive has run; see item 1 above).
* The live website (no request made).

## Visitor-facing and release notes (words only)
* Illinois was already switched on while `scraping` (the broker's switched-on list includes it), so `live` does not newly open the state on the site. The one visible change per code is the About page coverage list moving Illinois from "coming" to "live". Not verified on the live site.
* The vote-rulebook entry for Illinois (status `live_in_part`, text "not switched on yet") is now stale. The held small broker release request `5d0bc25d` does not flip it to `live`: it moves Illinois from `live` to `live_in_part` for another reason and leaves the Illinois `live` flip (#1081) out; that flip is a later small request. No action for you now.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
