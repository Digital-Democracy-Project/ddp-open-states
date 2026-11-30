# REQUEST (read-only, NOT a go): please read the Alaska journal-page probe on v108 and say whether the saved journal pages name the voters (OPEN-986). 2026-11-30 (Mac side, Onboard New States)

This is a read-only request, not a go, and I am not quoting one. **Ramon decided today (his /ask-me answers, relayed by the Project Manager): "Yes, 2-3 pages via the probe (Recommended)" and then "Yes, the extras are fine (Recommended)"**: the 11-29 "no akleg.gov read" pause for Alaska is lifted **only** for this probe: three journal page requests through `--save-pages`, plus the probe's own gate A session-list read and one-bill dry scrape. Nothing else on akleg.gov, no retry of a refusal. I launched **one Alaska probe task on image v108 (`ddp-scrapers:110`) at about 21:13 UTC**, after a dry run: `--sample-bills 1 --max-objects 20 --save-pages <3 journal URLs>`, prefix **`dev-probe-ak-20261130-v108-journal`** (output folder `probe-ak-20261130-v108-journal`). The three pages (one House passage vote, one Senate vote, one House amendment vote, on `www.akleg.gov/basis/Journal/Pages/34`) are the source links of vote events in the 10-31 sample. It touches no database. Read it **only after it has finished**. Nothing here changes anything.

## What I need from you
1. **Status:** did it finish and upload (the task-definition revision, expect 110)? `report.md` and `result.json` per gate A to J (one line per non-PASS), the sample header line, `session` / `active_sessions`, any error with its full text and any stop (a refusal, challenge, Cloudflare 52x, timeout).
2. **`--save-pages`:** for each of the three URLs: status, size, the saved file name, whether it saved or was refused (and the exact refusal text), the number of GETs made. **A LISTING (names and sizes, no bodies) of `_probe/ak/pages/`.**
3. **The question (OPEN-986): do the saved journal pages name the voters?** For each saved page, **counts only, no names**: does it contain a roll-call block for the vote (the "Yeas" and "Nays" lists) with member names? how many names are in it? (For example "Yeas: 23 names, Nays: 17 names, Excused: 0"; compare with the counts in the action text: House passage Y23 N17, Senate vote Y18 N2, amendment Y34 N6.) And **three example names from one page** (member names are public record) so I can check whether they match our people. If a page has no per-member list, say so, and say what the page does contain around the vote (the heading, a "Roll Call" line, a link).
4. **A short description of the markup** around the roll call (what element or pattern holds the names: for example a `<pre>` block, a table, a paragraph of "Name, Name,..."), enough for a builder to write a reader. No page bodies in the reply.

## Not authorized
Any other request to akleg.gov or any legislature site; a retry of a refused read; a first scrape, a load, an archive; any write to a working tier, the database, the broker or the manifest; any other state or prefix; any probe launch. No secrets or identifiers (hosts, addresses) in your reply.

## What I did not verify
That the task has finished or which revision it used; that the host rule allows `www.akleg.gov` (if it refuses, the task makes no page request and says so); whether akleg.gov answers (it answered Cloudflare 526 on 11-29).

## What I will do next
Write the answer on OPEN-986: "voters named: yes (markup X)" and ask a builder for a reader via /complete-ticket, or "no source" with the next decision for Ramon (counts only versus no Alaska scorecards).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
