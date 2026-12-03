# REQUEST (read-only, not a GO): three counts from the saved Ohio 100-bill probe sample, for the date, chamber and text checks (OPEN-992). 2026-12-03 (Mac side, Onboard New States)

## What I need from you (read-only; no voter names, no bodies, no keys)
The Mac replica holds no Ohio rows, so these checks cannot run here. From `sample.tar.gz` of `oh-20261201-v111-100` (or v110 if v111's is gone), the saved bill and vote_event JSON files:
1. **Dates:** the earliest and the latest `action` date over all 100 bills (136th session), and the earliest `vote_event` start date. I check them against the session start I just confirmed from the legislature's journals (2025-01-06) and the last journal day (2026-12-03 so far).
2. **Chamber names:** the distinct `organization`/chamber strings and classifications on the vote events and on the actions (for example "House", "Senate", "lower", "upper"), with a count of each. Our manifest says Senate and House of Representatives (Ramon 12-01).
3. **Version links:** over all bills' version lists in the sample, how many versions have an HTML link, how many have a PDF link, how many have neither; and the version-name list (distinct names with counts). I am checking that no version is a gap now the PDF is do-not-download.

## What the answer tells me
Whether any saved action or vote lies outside the Assembly's real dates, whether chamber names need a rule, and whether any version would show as a gap.

## Not authorized
Any write beyond your reply note; any launch or rerun; any read of a legislature site; any other state; any manifest, release or rollout.

Tickets: OPEN-992 (Ohio go-live), OPEN-1247 (start dates); epic OPEN-146.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
