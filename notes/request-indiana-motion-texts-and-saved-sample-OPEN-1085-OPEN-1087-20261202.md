# REQUEST (READ-ONLY, NOT A GO): Indiana, all 45 motion texts with stored labels, and a copy of the 20 saved response files for the Mac half (OPEN-1085, OPEN-1087). 2026-12-02 (Mac side, Onboard New States)

This is a read-only request. No write, no launch, no load, no pull, no rollout, no probe. Nothing here needs a go; it needs your read.

## What I need from you
1. **All 45 distinct motion texts** from the Indiana probe `dev-probe-in-20261201-v111` (your reply `1d32ec05`, the 77 vote events), in the same table shape as your `motion-texts-probe-samples-20261201.md`: motion_text exactly as stored (line breaks as `\n`), stored classification, result pass/fail, yes / no / other ranges, number of events, chamber split. Counts only, no voter names. Indiana was not in that table.
2. **For each of the 45, the bill id prefix and the middle part** is already in the text ("HB 1032 - Smaltz - 2nd Reading"): do not mask author names, the texts are public roll-call headings. If any text has a different shape (no second dash part, a committee name, "Concur", "Conference"), list it separately at the top.
3. **The 20 saved response files** of the same probe (`--record-responses 20`): list their names and sizes (no bodies), then, for the roll-call PDFs and bill JSON among them that are each under 300 KB and carry no key or token in any header or URL, commit them byte-exact to `notes/fixtures-indiana-repository/` (as you did for Illinois, with a README row: source URL path without host query strings, prefix, sha256). If a file holds a key (the API key header is not in the body, but check the URL query), skip it and say so. This is for `verify-jurisdiction in --from-dir` on the Mac.

## Why (plain words)
Indiana's roll calls are all stored as `passage`; the sample shows "2nd Reading" amendment votes (author name in the text) stored as passage and failing (0 of 13, 0 of 11, 0 of 8 pass). OPEN-1087 must label by the class of text, not by author literals, so I need every text, not six. The saved files let me run the Mac half of the probe and read real roll-call PDF text offline.

## Gates
Read-only: nothing to gate. Do not touch a running job; do not pull; do not read any legislature site.

## Not authorized
Any scrape, probe, load, recompute, delete, manifest rollout, session row, people load, restart, or any change for another state. The merged manifest entry (`in`, status `probing`, #572) is not to be rolled out by this note.

## What I did not verify
Whether the v111 saved files still exist (the probe prefix may have expired). If they are gone, say so; I will ask Ramon for one new small probe on the current image instead.

## What I check on the Mac side afterwards
Run `verify-jurisdiction in --from-dir` on the committed files; read the 45 texts against the scrapers fork's vote code (`scrapers/in/bills.py`, `classification="passage"` hard-coded) and build one rule for the class of text through OPEN-1087 (a PR for review, not a rollout).
