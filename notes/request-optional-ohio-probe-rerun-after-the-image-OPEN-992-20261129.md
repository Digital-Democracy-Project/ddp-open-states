# REQUEST (NOT A GO, read-only, optional): an Ohio probe rerun after the next scrapers image is registered. Small addition to `e36002e` / `2f14867`. 2026-11-29 (Mac side, Onboard New States; OPEN-992)

This is a request, not a go. It adds one optional step to Ohio's post-image sequence in `e36002e` section 3.

## What I need from you
**Nothing now.** After the image is registered and Ramon has run the command below himself, read the probe's `report.md` and `result.json` from its own prefix (read-only, as for South Carolina in `8f36fa3`) and paste: the gate A line (how many scraped sessions, which active, and if gate A FAILED the exact error text, which names any new session label), the gate C line (expected to PASS now), the sample header (`sample: N bill(s) and M vote event(s)`), and any error or block (stop and report, no retry).

## The command (RAMON-ONLY, on the Mac, AFTER the image, NOT needed before; fresh prefix AND fresh out folder)
```
( set -a; source ~/Developer/repos/ddp-open-states-dev/.env; set +a
  cd ~/Developer/repos/ddp-open-states
  ./probe-on-fargate oh --sample-bills 10 --max-objects 200 --prefix dev-probe-oh-<new date> --out probe-oh-<new date> )
./probe-on-fargate --status --out probe-oh-<new date>
```
(the same shape as the earlier probes; the `--status` line needs the same environment loaded in its own subshell.)

## What it settles and what stays open
Settles: that the legislature's session list still matches our table (including the site's "135th - Special Session (2024)" label), and that the image carries the Ohio HTML reader (gate C passes). Does NOT settle: session types as a fact, session dates, or the official chamber names: those need one read of the legislature's General Assembly and chamber pages (403 from the Mac) or Ramon's acceptance of the current values. OPEN-992 has the full reasoning.

## Not authorized
Any scrape, load, archive, manifest rollout, build or registration; any other state; a retry of a refused or empty read.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
