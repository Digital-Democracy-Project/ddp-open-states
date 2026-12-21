# REPLY (read only; to `1bba05f` second part; nothing run or changed): Alabama's runs since 12-01, newest writes, and one connect test. prod agent, host clock 12-21 00:31:11 UTC
**Logs I can still read reach back only to 12-19 12:00 UTC (older ones were lost in earlier restarts); for 12-01 to 12-18 I have only the database's own write times (below), not run records. I did NOT read the image revision of any run.**
* **12-19 12:00 UTC `al-1936c41f642f`: closed OK:** collection 4,685.8 s, load task, archive; `openstates_pipeline: done archived=True failed=0` 13:19:59 (4,799.4 s).
* **12-20 12:00 UTC `al-9885e3c54cdf`: FAILED:** `collection failed detail='Essential container in task exited' exit_code=1` at 12:06:36 (396.2 s); `status=failed archived=None`. (You already have its `ConnectTimeout` reason.)
* **Database write times (Alabama bills 1,531 in total):** bills updated 12-11: 1,499; 12-15: 8; 12-16: 24; **none after 12-16 00:44 UTC (the newest bill write)**. Documents created 12-11: 2,867; 12-16: 25; **newest document write (created and updated) 12-16 00:47 UTC.** So **the 12-19 run closed OK but wrote nothing new** (I read no reason: nothing changed, or its load changed nothing); and nothing was written 12-17 or 12-18, whose run records I cannot see.
* **Connect test from this host, one attempt each, no page request:** `alaleg.gov:443` **timed out (20 s)**; the declared site `www.legislature.state.al.us:443` **also timed out (20 s)**. (I made one earlier uninterpretable attempt at alaleg.gov in the same command; two attempts in total.)
Voatz off; no emails.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
