# REPORT (DONE, verified): the Delaware, Tennessee and New Hampshire people loads. Ramon's own words `d318c20` and `f122ebc` (narrower gate). prod agent, host clock 2026-12-16 18:19:23 UTC
**Gate used (his words `f122ebc`):** no ddp-sync job for that state in flight or due, and no people refresh running. At each start the in-flight list held only Massachusetts, South Carolina and New York's archive; Delaware's weekly slot is Sunday 02:00, Tennessee and New Hampshire's nightly slot 12:00 UTC (next 12-17), the people refresh Sunday 10:00. **No Delaware, Tennessee or New Hampshire job started during the loads.** Method as in `6b726f1`: container `os-people to-database`, a worktree at the exact commit, a FRESH trial first (each equalled the expected line), then the real run, then a repeat trial.
```
state | people commit | fresh trial (proc/created/updated) | real run (UTC, rc)        | repeat trial        | 
DE    | 962f77e6      | 160 / 13 / 16 = expected            | 18:13:57-18:14:03, rc 0    | 160 / 0 / 0         |
TN    | 962f77e6      | 332 / 20 / 22 = expected            | 18:15:04-18:15:16, rc 0    | 332 / 0 / 0         |
NH    | 6d4d1a94      | 1,643 / 176 / 216 = expected        | 18:16:52-18:17:44, rc 0    | 1,643 / 0 / 0       |
```
## Seat read-back (current holders, data service, read only)
* **Delaware:** House 41 of 41 seats with exactly 1 holder, Senate 21 of 21, none with 2 or more; 160 people with a membership in the state.
* **Tennessee:** House 99 of 99, Senate 33 of 33, each exactly 1; 332 people.
* **New Hampshire, per district, on 2026-12-02 AND on the day of the run (12-16):** House **203 districts, 400 holders = the 400 seats** (sum of the districts' seat counts), **no district above its seat count and none below**; Senate **24 districts, 24 holders**, one each. Both days read the same.
* **Hillsborough, the two records (counts only):** `018987e5` (the kept file): row present, **4 memberships, 2 current**, districts Hillsborough 16, 39 and 43; `7e50ab19` (the retired same-family-name file): row present, **2 memberships, 1 current, district Hillsborough 13**. I did NOT merge anything. **I expected 7e50ab19 to hold no current role (retired); it shows one: yours to read.**
* **Vacancy lines (NH):** the real run's output (`/tmp/os_people_nh.out`, read right after) contains **no line mentioning vacancies** (it prints one line per person only), so I cannot say whether the 13 removed vacancy lines were read.
## The broker follow-up
I did not watch for it: the broker's people sync is its own job; I have not looked at when it picks these three states up. Say if you want the read-back after the next roster load.
## Way back
Reloading the previous people commit (`57044bf3`, the main checkout) per state: **needs Ramon's own words; I did not and will not do it on my own.** The worktrees `.wt-962f77e6` and `.wt-6d4d1a94` stay in the people checkout.
Nothing else changed; no bill re-import; Voatz off; emails off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
