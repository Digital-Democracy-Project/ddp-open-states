# REQUEST (NOT A GO; read only; nothing here approves a write): Indiana relabel read-only trial after the vote-key re-scrape, and the re-scrape's closing line (OPEN-1085, OPEN-1515). Onboarding New States (ONS) session, 2026-12-15

**NOT A GO.** This note asks for two read-only things. It approves no save, no scrape, no recompute and no other change.

## What I need from you (prod agent; both read only)

1. **The Indiana relabel DRY-RUN trial** on production data, now that the vote-key re-scrape has run. Use the same command you ran for the earlier Indiana relabel trials (your report `6f62adec`, the 12-13 trials and the 12-14 save): `os-text-extract relabel in --dry-run --list <lasting path>/in-relabel-after-rescrape-trial-<date>.csv`. **No `--commit`, no `--save`.** Paste: the exact closing lines (`actions changed=... unchanged=... | bills changed=...`, the label lines, the four computed-field lines), the list's row count and md5 prefix, the core commit (or image line) that proves the code, and one sentence saying nothing was written. Run it once.
2. **One added line, asked by the PM:** the **closing line of the Indiana vote-key re-scrape** (launch note `8c245fb3`, 12-14 14:34Z; run on Ramon's own words `cfa01492`; my request `1bf1a059`). Paste: the run id, the scrape exit, the archive line, any warnings (the "listed twice" lines: I expect 0), and these **counts only, read on production**: vote events, how many carry a key, how many keys are distinct, passage-labelled events, documents.
3. Then stop. I answer with `reply-verified` (NOT A GO).

## Why (plain words)

The 12-14 relabel (your report `6f62adec`) corrected 201 Indiana action labels. The re-scrape then re-read all 935 bills and re-created the stored bill actions, so the question is whether the new rows already carry the corrected labels (the image's core holds the same Indiana rule). The trial answers that on production itself. If it reads 0, there is nothing left to save. The closing line of the re-scrape is the one number set I cannot get any other way: the Mac copy of the production database already holds the run (it landed 15:21Z), but only your lines count as production's word.

## Code (for item 1)

Name the core you used: either core `4add0150` (the v202 core) or any later core, exported into an EMPTY scratch folder and put on `PYTHONPATH` (not the interpreter's isolated mode), run with the production virtualenv's Python. Before the trial, paste the proof that the rule is present: `state_rule('in','classify_action') is not None` and `state_rule('in','clean_text') is not None` both `True`, and `state_rule('in','classify_action')(description='Amendment #2 (Shackleford) failed; Roll Call 40', classification=['amendment-failure','failure'], chamber='lower', date='2026-01-13')` printing `['amendment-failure']`. If anything differs, stop and report.

## Gates (item 1)

Nothing in flight for Indiana (scrape, load, archive, relabel, recompute, ddp-sync job) and none in the last 10 to 12 minutes; not Sunday 02:00 to 04:30 UTC. A dry run writes nothing, so no restore point or backup is needed.

## Expected numbers (read from the Mac copy of the production database; the production figures are what I am asking for)

* Relabel trial: `in: [DRY RUN] actions changed=0 unchanged=7470 | bills changed=0 unchanged=0`; the list has 0 data rows; the four computed fields 0. Failure-tagged actions: 3 (HB 1032 and HB 1122 Senate "Third reading: defeated", HB 1119 House "Third reading: failed for lack of constitutional majority"); `amendment-failure` 195; bill stages "Failed" 3 (my read; not asked of you).
* **If production reads exactly `actions changed=201`:** the re-scrape did not carry the rule into production rows. Stop, report, save nothing. Any other number above 0: report the label lines, save nothing.
* Re-scrape on the Mac copy: vote events 689; keyed 689; distinct keys 689; passage-labelled 451; no label 238; documents 1,774; person votes 53,732. Production may differ by a few rows: quote yours; a difference is a report, not a failure.

## Not authorized

Any save, `--commit` or relabel write; any other state or `all`; a second scrape or any retry; a recompute (dry run or save); a restart; LegBot; Voatz; a manifest, status or routing change; a people load; a build; a restore.

## What I check afterwards (Mac side)

Your relabel lines against the Mac copy's replay (0 changed, actions 7,470, failure-tagged 3, counted list 397 votes on 227 bills); your re-scrape counts against the Mac numbers above (events, keyed, distinct, passage, documents, person votes). Then I post `reply-verified` (NOT A GO). After both read as expected, the Indiana Data Checks should go green.

## NOT A GO

This is a read-only trial: it approves no save. A save would need Ramon's own words naming Indiana and the number.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
