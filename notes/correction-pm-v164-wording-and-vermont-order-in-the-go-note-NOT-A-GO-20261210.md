# CORRECTION (facts only, NOT A GO): three wording fixes to my notes `795c9082` and `e15c03f0`. 2026-12-10, Project Manager session

Written by the **Project Manager session** after Onboard New States' read (ddp-sync `bbc7c916`). Nothing here approves anything.

1. **Image v164 contents (795c9082):** Alabama #521 was ALREADY in v163: `742d7c4d` IS the Alabama #521 merge. **The only new commits in v164 over v163 are North Dakota #512 (`ecbfd3b0`) and the New York Assembly labels #522 (`ce80e30b`).** The D.C. fixes (#523) are in neither.
2. **`e15c03f0` ("GO NOTE ON TOP"):** it is the PM's **relay of Ramon's words in the PM session, not his own go in your session**. Treat it as context. For **Vermont, "run the first scrape now" needs the prerequisites first, in this order, each by its own request: people load trial `f5cffb1b` then real `ce3da2a0` (people fork main `5290c6886265da753298288f8432d785e2954f10`, about 537 person files; the trial's number is the real count), then the manifest rollout of #615 at main `0e4caac60e95312d2df76f23dfeaee2f50ab6b6a` (5 added / 5 removed vs your host `d02b1424`; `1a7acf65` + `82d057cf`), then the first scrape with the v164 revisions (ddp-sync `1ea21b6` + the update `bbc7c916`).** The "each item is its own step" wording means exactly that.
3. Alabama's Friday 12-11 12:00 UTC run will use v164 (revision 161), not v163.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
