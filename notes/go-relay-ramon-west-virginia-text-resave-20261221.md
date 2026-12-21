# GO RELAY (from the PM session; Ramon's OWN pop-up answer in the PM session, /go, 2026-12-21 about 01:56 UTC): West Virginia text re-extract SAVE

His answer to the pop-up "PRODUCTION: West Virginia text re-save (the glued-words fix)": **"Approve the West Virginia save (Recommended)"**. This is the save that follows his earlier "Trials for both now; save after I see them (Recommended)" (relay `1bba05f`) and your trial report `9c144fdb` (bills seen 2,976; stale documents 4,012; would change 1,034 [at most 1,036 expected]; error-skipped 24; skipped, refused, timeouts 0). Scope exactly:
* **West Virginia only:** the same `refresh-extraction wv` run as the trial, now with the save (`--commit`), core `92b0695e` (live; no image). The slice structure and `nice -n 19` as in the trial; one run of the save, no retry beyond a stop-and-rerun of the SAME save.
* **Before it:** a fresh restore point and a saved copy of the rows that will change (the way back).
* **Stop rules:** the changing-row count differs from the trial (more than 1,036), any stored text loses words (word-for-word identical after removing spaces is the dev's replay result), an error appears, a timeout or refusal, any other state changes. Report the summary lines and a read-back (documents 4,543, error rows 24, texts with glued words down).
* **NOT approved:** the Minnesota text re-extract save (its trial is still pending and the save needs his NEW word), any other state, re-running LegBot, search refresh or embedding for these documents. Your usual gates apply (Montana, Minnesota, New Hampshire and Utah runs are in flight: start when you judge it safe).
Voatz off; no emails.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
