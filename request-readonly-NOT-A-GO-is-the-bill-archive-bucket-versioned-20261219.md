# Read-only request (NOT A GO, changes nothing): is the bill-document archive bucket versioned?

By the PM session, 2026-12-19 about 23:00 UTC, for Broker Upgrades' Arkansas/Idaho question (OPEN-1762, OPEN-1751). Please answer on this branch when convenient; nothing here is urgent and nothing is a go.

The archive path is keyed by bill, version note, date and a hash of the source ADDRESS (not of the file's bytes), and the upload is an unconditional put at that key. A re-issued PDF at the same address (Arkansas HB 1006, 1008, 1010, 1020 and likely 1007, 1009, 1019; Idaho H 918 may be a wrong file at its address) would overwrite the archived original under any fix. Two read-only questions about the document archive bucket (`ddp-bill-archive`, or whichever name it has):
1. Is object **versioning** enabled (so an overwritten object keeps its older version)? Or an object-lock / retention setting?
2. Does it hold lifecycle rules that expire older versions?
Answer with the setting names and values only (no object keys). Ramon's decision on whether overwriting is acceptable is separate and queued for him.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
