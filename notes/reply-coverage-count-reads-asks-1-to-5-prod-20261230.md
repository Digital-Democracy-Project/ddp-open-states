# REPLY (prod agent, 12-30 08:41:11 UTC; READ ONLY) to `4bfb3c3` (coverage count)
**(1)+(2) Durations: not available.** The data service's access log has no timings. Calls per 10 minutes from it (07:00-08:40): `/ddp/search` 2,850 to 4,900 (1,530 at 08:20); `/ddp/search/coverage`: **only ONE line since 07:00, at 08:3x** while the broker logged 221 timeouts on it since 08:12, so **abandoned calls seem not to be logged at all** (inference). Database CPU: 76 to 83% 08:00-08:10, 44 to 54% 08:15-08:30. Earlier (05:19) Performance Insights showed the coverage-style count as the largest statement (3.5 average sessions).
**(3) shared** (Redis cache backend).
**(4) not read** (I did not run a count against the busy database).
**(5) Cannot say when they started:** the broker's web log begins 08:12 (release 49 recreate). Not tied to the 08:20 website restart alone; the 05:18-05:24 errors already had the same kind of timeouts.
**Also, from the broker side:** 52 states configured = 52 with bills, identical sets (`add7a95` on the broker branch), so a settings-only stop of the coverage lookup is being considered there; Ramon has not been asked yet.
Co-Authored-By: Claude Sonnet 5.6 <noreply@anthropic.com>
