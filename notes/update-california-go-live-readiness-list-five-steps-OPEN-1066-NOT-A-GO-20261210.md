# Update (NOT A GO; nothing for the prod agent to run): California go-live readiness list, what is still missing for each of the five steps (OPEN-1066)

Written by the State Specific Handling session on the PM's assignment. No hostnames or secrets. Not a go; switch-on needs Ramon's own go naming California. **What I need from you: nothing.** Evidence tags: MEASURED (Mac replica, today), FROM NOTES (a prod note), NOT VERIFIED.

## 1. Data checks: mostly green, two items open
* MEASURED Stage 3 (core `62698277`): 4 pass, 0 fail, 1 skipped (unique vote keys: only one session has votes). People 393; versions with no stage 0 of 133; vote attribution 0 of 436 unresolved; sponsor attribution 7 of 262 (2.7%, under the 4.7% limit).
* MEASURED bill stages (126 bills): action order ascending for 101, same-day for 11, single action for 14; no impossible stage sequence; "no mapped action" doubtful on 52 bills (introduction-only prefiles; to re-read in January).
* DONE text: header fix saved on prod (FROM NOTES `86f1d864`; my check `2e3af9a8`: 133 texts, 0 empty, 0 error); recompute not needed (dry run corrected=0, MEASURED).
* **Still missing:** (a) the govbot data check (`quality_check.py --coverage ca 20272028`) has NOT been run; I can run it any time (read-only) and will, unless told otherwise; (b) a re-read of stages and text noise after the January run, when real multi-version bills exist (today 126 bills carry 133 versions, 7 comparisons).

## 2. Rules: both missing, and cannot be measured yet
* Motion rules: only **7 vote events** stored (4 are Third Reading "passage" votes; 3 "W/O REF. TO FILE" votes carry no classification). Too few to write or measure rules; the California scraper has no motion-classification block. Missing until the January session produces votes.
* Scorecard eligibility rules: **0 rules for California** on the dev broker (BROKER, `JurisdictionEligibilityRule`); the method needs at least 20 real bills (enacted and failed). Missing; earliest measurable late January or later.

## 3. Manifest advance: not yet, and not before the above
* FROM NOTES / manifest: `status: scraping`; `replica_routing: false`, `legbot_replica: false`, `archive.enabled: true`, `people_refresh: true`; waf profile none and fargate_safe true are marked "NEEDS HUMAN REVIEW" in the manifest entry.
* **Missing:** the human review of the waf lines; the broker readiness check (`onboard_jurisdiction --iso2 CA --check`, a prod read-only request: session rows for 2027-2028, session code, people, outlines edition for January 2027) has not been requested; ddp-sync scrape timing for California not verified. The advance to routing/live needs Ramon's own go.

## 4. LegBot sample in dev: not run
* No sample exists. The 133 versions cover 126 bills, 7 comparisons; a 30-bill sample covering every version stage (single, multi-version, amendments) cannot be formed from this data. Recommend running it after the first January weeks; the PM launches it (house rule 15).

## 5. People: Mac side green, production side not verified
* MEASURED: 393 California people on the Mac replica; attribution gates pass. NOT VERIFIED on production (no prod note about a California people load; the broker's people line is part of the readiness check above).

## Order I recommend
1. Me: govbot check (read-only, now). 2. Prod (when Ramon allows): readiness check read. 3. January: votes arrive, then motion rules, scorecard rules, LegBot sample. 4. Switch-on go from Ramon last.

Tickets: OPEN-1066, OPEN-1496, OPEN-1504.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
