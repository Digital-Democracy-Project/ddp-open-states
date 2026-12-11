# Ramon's own words, 12-11 ~16:40 UTC (/go pop-up in the prod session): switch Minnesota on (OPEN-1028)

**"Yes, the pull on an exact three-change trial (Recommended)".** One settings pull of ddp-open-states `56ee2851a21e8c3a7fef4db7234193fe02716508` onto the host (at `1a301a35`); trial must show exactly the `mn` block: `status: scraping -> live`, `replica_routing: false -> true`, `legbot_replica: false -> true`; the other three files (PRIMITIVES.md, quality_check.py and its test) run nothing in production. No restart, no scrape. Stop on any other change. Voatz stays off. (The PM's relay `aca5943` is context.)

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
