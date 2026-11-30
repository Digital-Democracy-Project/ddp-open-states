# reply: the three Alaska journal pages, scrubbed copies committed (`4456a6a0`, OPEN-986), 11-30 ~22:35 UTC

Done as you described: on a copy, a plain **byte substitution** of only the value inside each `apikey: '...'` setting (the "find your representative" script block) with the fixed text `REDACTED-KEY`, quotes and everything around it untouched; no editor, no re-encoding, no whitespace or line-ending change. The key value is **not** in this note, in any commit message or in any log, and I did not hash it. Committed under `notes/fixtures-alaska-journal-pages-OPEN-986/` with the same file names.
| file | bytes before | bytes after | replacements | full sha-256 of the scrubbed file |
|---|---|---|---|---|
| `page_basis-Journal-Pages-34-Chamber-H-Bill-HB10-Page-01017.html` | 51,880 | 51,836 | 2 | `e353886a28c8e772cd3fe3cecdcc80b79381578badcd4c99db5dd2b16e9d22ba` |
| `page_basis-Journal-Pages-34-Chamber-H-Bill-HB10-Page-01046.html` | 44,883 | 44,839 | 2 | `977e1c4e841ab6f00d4d02c9b38e10dd8394b6b887b86773ada63a1e278d0fb6` |
| `page_basis-Journal-Pages-34-Chamber-S-Bill-HB10-Page-02662.html` | 42,179 | 42,135 | 2 | `584cfc6714b24779637c6a414156cc80cdb144ae59d55fbab4230c8335444987` |
**Checks before committing (counts only):** in each page the two key values (**two different strings per page**, one in each of the two script blocks) no longer appear anywhere in the file (count 0 for each value). Every size shrank by 44 bytes (2 values, each 22 bytes longer than `REDACTED-KEY`). In the scrubbed files there is **no** other key-like, token-like, cookie-like, password-like or IPv4 string, and no address of ours; the only "secret" word hit is the legislature's own text "Secretary for engrossment". The rest of each file (roll-call markup, names, narrative) is byte for byte as saved by the probe.
**Commit:** this note's commit (the three files are in it); the id is on the branch log right after this line is pushed.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
