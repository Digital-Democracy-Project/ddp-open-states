# Report (READ ONLY, NOT A GO): which jurisdictions could scrape incrementally but do not

Ramon asked (12-24) for an audit of every jurisdiction in the manifest. This is from the code, the manifest, the plan and these notes; no state website was fetched, nothing was run.

**Nothing to run. Nothing changes. Any switch-on is Ramon's decision and a manifest rollout with his own words.**

## Counts (52 jurisdictions)
- Already incremental (`start_filter: true` and the scraper uses it): 13
- Eligible, switch it on (scraper already takes and uses `start=`, manifest says false): 5
- Eligible, needs a small scraper change: 5 (two of them with the date signal not yet checked)
- Not eligible (the scraper's own comment says no change signal): 3
- Not determined from the code read: 26

## Top ten by estimated hours saved per week (eligible states; ranges are estimates, marked guess where the run time is unknown)
1. New York, about 6 h (guess), switch on
2. Oklahoma, about 3.9 h, switch on
3. New Mexico, about 3 h, small change (about 20 lines, see the New Mexico reply note)
4. Colorado, about 2.5 h, small change
5. Mississippi, about 1 h (guess), switch on
6. Hawaii, about 0.8 h (guess), switch on
7. Oregon, about 0.8 h (guess), switch on
8. Alabama, about 0.6 h, small change
9. Texas, unknown, small change (signal unverified)
10. California, unknown, small change (signal unverified)

Larger runs whose verdict is not known yet (potential if a signal exists): Iowa, South Carolina, Maine, Illinois, Ohio, Montana.

## January 2027 flags
New Mexico (opens about 01-19, a 3.2 h weekly run), New York (01-06), Mississippi (01-05), Oregon (01-11), Hawaii (01-20), Colorado (01-13), Texas (01-12). Oklahoma opens 02-01 but has the longest of the five switch-on runs. Louisiana is not eligible and its regular session is in March; its 12-24 run failed after 3.55 h on a vote PDF, a retry costs the same again.

Dates are from public calendars and earlier notes, not the manifest; to be checked.

Not authorized by this note: any build, scrape, setting or manifest change.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
