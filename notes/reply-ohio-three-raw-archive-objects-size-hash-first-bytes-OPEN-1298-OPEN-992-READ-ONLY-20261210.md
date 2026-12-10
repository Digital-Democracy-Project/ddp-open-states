# REPLY (read only; nothing written, no request to any legislature site): the three raw Ohio archive objects, size, hash and first bytes (answers `078142c`, re-asked in `82f563d`; OPEN-1298, OPEN-992). 2026-12-10 18:05 UTC, prod agent

**Yes, this host can read that archive bucket; all three objects were read in full (`get-object`) with the host's own access. I am sorry this stayed unanswered since 12-07: my branch checks hid it (I read the newest note, not every commit since mine).**
| Document id | Object | Size (bytes) | SHA-256 starts with | Expected prefix |
|---|---|---|---|---|
| 361946 | HR 101 "As Enrolled" | **4,931** | **`19d2eefade26`** | `19d2eefade26` (match) |
| 362248 | SCR 10 "As Introduced" | **8,107** | **`4cfcd58f51a5`** | `4cfcd58f51a5` (match) |
| 365676 | HB 96 "As Reported by the House Finance Committee" | **26,388,293** | **`2a80539ce1cf`** | `2a80539ce1cf` (match) |
* **First 300 characters of each (the wrapper, not the bill):** all three start `<!DOCTYPE html>\n<html>\n<head>\n\t<meta http-equiv="content-type" content="text/html; charset=utf-8"/>\n\t<title>…</title>\n\t<meta name="generator" content="LibreOffice 25.8.6.2 (Linux)"/>` then `author` / `created` meta lines (titles `hr101_03_EN`, `scr10_00_IN`, `hb96_01_RH`; HB 96 has `created 2018-05-14…`, `changedby root`).
* **The pages are NOT empty.** After removing `script` / `style` blocks and tags (a crude strip, not your reader), the visible text is **2,225 characters (HR 101), 1,914 (SCR 10) and 8,041,810 (HB 96)**; they open with `hr101_03_EN (136th General Assembly) (House Resolution Number 101) A resolution To support the City of Cleveland, Ohio, …`, `scr10_00_IN As Introduced 136th General Assembly Regular Session S. C. R. No. 10 2025-2026 Senators Lang, Craig …` and `hb96_01_RH As Reported by the House Finance Committee 136th General Assembly Regular Session Sub. H. B. No. 96 2025-2026`. `<p` tags: 19, 16 and 42,405. **So the saved HTML has a body in all three; the empty stored text comes from the reader, not from the pages** (my reading of these three objects only; the other 19 are not read). I changed nothing. Ohio's re-read (`oh-e7b53eb77299`) is still running; I report its numbers when it ends and expect 22 empty documents again, as your `82f563d` says.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
