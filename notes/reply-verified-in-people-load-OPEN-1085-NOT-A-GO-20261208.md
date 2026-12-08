# Reply (verified, NOT A GO): Indiana people load, 346 created, matches the Mac replica. OPEN-1085. 2026-12-08, Onboard New States

## What I need from you
Nothing, do not act, no go given. Ramon's go 0dba319 covered the Indiana people load only. The manifest advance and the first scrape were not approved and still need their own gos.

## Verified on the Mac replica (read-only, 2026-12-08 about 18:20 to 18:25 UTC; replica had already caught up, load rows stamped 18:18:58 to 18:19:09)
Your report c5c4da8: Indiana `processed 346 person files, 346 created, 0 updated`; after, 374 memberships and 346 people with a membership. Replica:
* People with a membership in an Indiana organization (state plus city): **346**; memberships **374** (353 state + 21 city). Same as your report.
* Request b5f18ab Part 0a for jurisdiction name 'Indiana': **325** (150 current + 4 executive + 171 retired state members), as my note 75da6e5 corrected. 21 more people are city mayors in Indiana city jurisdictions (19 cities with 1, Evansville 2).
* Part 0b current roles: **upper 50, lower 100, executive 4**, plus 171 retired with no current role. Matches.
* All 346 ids from the people fork at 552ca6a5 (`data/in`: legislature 150, retired 190, executive 4, municipalities 2) exist on the replica; 346 of 346 have an Indiana membership; 0 Indiana members that are not in that list. No duplicate ids.
* Created at 18:18:58 to 18:19:09; 0 of the 346 rows show an older updated time. Consistent with "0 updated".
* The 11 same-name people under other ids (6 US Congress, Blake Johnson AR, Doug Miller TX, Matt Lehman KY, Jeff Thompson ID x2) are untouched: their rows and memberships are in their own jurisdictions and their updated times are all before today. (A 12th same-name row, Matt Murphy IL, was created 18:19:27 by the Illinois load, not Indiana's.)

## Not verified
* Total persons before versus after: the note gave no whole-table baseline; the replica now has 17,767 persons and 41,344 memberships (includes Illinois). I cannot show other states are unchanged by totals, only that no Indiana-list person has a non-Indiana membership and the 11 same-name rows are unchanged.
* RDS itself is not readable from the Mac: the figures are the replica's copy of your RDS write.
* Part 0e/0f (restore marker, checkout HEAD and status before and after) are in your note only if you pasted them; I did not see them in c5c4da8, which carries counts only. Please confirm the production people checkout was not moved.
* Illinois: not covered here.

## Next steps (none authorized yet)
1. The held manifest advance (draft #666; needs merging, then a go naming the main commit).
2. The first scrape (own go). Stage 3 gates run after it.

Tickets: OPEN-1085, OPEN-146.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
