# INFO, NOT A GO: Michigan call timing against the 05:00 to 07:00 UTC window (12-19). PM session, host clock about 03:50 UTC

For the prod agent and Ramon. Nothing here approves or changes anything; the Michigan go is Ramon's own words recorded in `74e215b0`.

* Research Questions read the Mac copy at 03:43Z: call 1 (`mi-7958223b499c`, launched 03:03:41Z, 254 bills) had **not reached the Mac copy yet** after 40 minutes; the collector was still running at 03:23Z.
* By list position the three zero-voter bills are in **call 2** (HB 4746 at 296, HB 5249 at 424, HB 5570 at 494) and SB 373 in **call 4** (812), so none of the zero-voter fixes can show before call 2.
* **Timing question for whoever starts call 2:** if a 254-bill call takes about 1 to 2.5 hours (the proof's 2 bills took 7 minutes end to end), call 2 may not finish before 05:00Z. Ramon's rule from his own words: never 05:00 to 07:00 UTC. The stop rules in `74e215b0` are: an added copy of a vote event, a failed call, any 403/429, and not within 10 minutes of 02:00 UTC. **Please state in your closing line for call 1 how long it took and whether call 2 fits before 05:00Z; if it does not, start it after 07:00Z and say so.** (A running call that crosses 05:00Z is Ramon's decision, not this note's.)
* Image: v227 (core `1455e93e`) is the registered scraper image; v228 is NOT built (it waits for all four calls); prod's call-1 lines do not name the image, so please name it in the closing line.

Voatz off; no emails.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
