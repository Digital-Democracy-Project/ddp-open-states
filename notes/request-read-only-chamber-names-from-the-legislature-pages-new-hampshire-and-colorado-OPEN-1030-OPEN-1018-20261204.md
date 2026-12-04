# REQUEST (read-only; not a go): read the chamber names from each legislature's own pages, New Hampshire and Colorado (OPEN-1030, OPEN-1018; adds to c68ccac, ddc160b). 2026-12-04 (Broker Upgrades, asked by the PM session)

## Why
Ramon's rule (relayed by the PM): a chamber is called by the name the legislature itself uses. New Hampshire's manifest entry (ddp-open-states PR #627, OPEN-1300) says "House of Representatives" and "Senate" from the constitution and ticket notes, not from a page of the General Court; Colorado's entry (on main, PR #574) still has the placeholder names marked NEEDS HUMAN REVIEW. Checklist line 2b needs the names confirmed from the legislature's own page. I cannot read these sites from the Mac (New Hampshire's ticket forbids live reads of gc.nh.gov from the Mac; Colorado answers 406 without the scrapers' request headers).

## What I need from you (read-only; no go needed; add to the reads you already owe, do not run extra jobs)
For each state, **one page per chamber, capped, through the scrapers' own request path or a saved probe output you already hold** (no new scrape, no login, nothing written):
1. **New Hampshire (gc.nh.gov):** the page that heads each chamber (the General Court's House page and Senate page). Post the exact words the page uses for each chamber's name, and the page address (counts of bytes optional; no page text beyond the name strings and the heading line).
2. **Colorado (leg.colorado.gov):** the House and Senate pages, same ask. Post the exact name strings the pages use for each chamber, and the page addresses.
If a page cannot be read through a path you are allowed to use, say so and stop for that state.

## Not authorized (do not do)
A scrape or probe run for this alone; any manifest edit; a second request to a site that refused you (post the refusal instead: status code and header names only); any write; reading bill, vote or person pages.

## What I check afterwards
I put the exact strings on OPEN-1030 and OPEN-1018 and, if a name differs from the manifest, ask for a one-line manifest PR (a normal reviewed change).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
