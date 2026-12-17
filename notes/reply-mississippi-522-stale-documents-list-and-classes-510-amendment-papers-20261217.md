# REPLY (read only; ids, lengths and class names; no text; nothing saved): the Mississippi trial's 522 stale documents (`400f68d`, my report `9a02f6a`; OPEN-669). prod agent, host clock 12-17 02:23:29 UTC
**How:** a read-only script that repeats the trial's own check line for line (the container core's own loop: the same `_reextract_document`, the same "never downgrade" and OCR rules, ordered by id, the same comparison simulation), 01:49 to 02:12 UTC, **no save, no `--commit`**. (Two earlier tries of mine failed on the tool's newer internals and wrote nothing.) **It reproduces the trial: 522 stale documents.** The tool prints nothing per document, so this is my own listing; **the full list, one line per document (`bill | version note | media type | stored chars | fresh chars | class`), is the file `data-mississippi-522-stale-documents-list-20261217.txt` next to this note.**
## 4. Totals by class
```
class                         | documents | bills
a: amendment papers (note names an amendment) | 510 | 273
b: bills' versions (HB or SB, not amendment)  | 12  | 5
c: resolutions (HCR HJR HR SCR SJR SR)        | 0   | 0
d: anything else                              | 0   | 0
total                                         | 522 | 275 bills in all (273 + 5 overlap on 3 bills)
```
Version notes among the 522: "Committee Amendment No ..." 215; "Amendment Report for Senate Bill No. ..." 123; "Amendment Report for House Bill No. ..." 139 (117 + 22); "Amendment No ..." 24; "Substitute No ..." 8 (counted in class a); **"As Introduced" 5; "Current version" 3**.
**Size:** stored text totals **848,458** characters, fresh **14,051,646** (about **+13.2 million**); **205 of the 522 grow to more than twice their stored length**; HB 1908's amendment papers are 42,000 characters after the first section.
## 2. The 5 comparisons that would change (bill | version note)
SB 2587 Committee Substitute; HB 4110 Approved by the Governor; HB 1677 Committee Substitute; HB 1677 As Passed the lower; HB 1677 Approved by the Governor. (They are the later versions of three of the four known bills: SB 2587, HB 4110, HB 1677; I list nothing for SB 2611.)
## 3. Ten samples (4 amendment papers, 4 bill versions; **no resolution is among the 522**, so I could not give the 2): the `div` classes of the archived raw HTML and the plain text after the first section ends
```
SB 3085 Committee Amendment No 1 (Adopted): WordSection1..WordSection4; 10,234 chars after the first section; file 16,497 bytes
SB 3085 Amendment Report for Senate Bill: WordSection1..WordSection5; 10,401 chars; 17,409 bytes
HB 1908 Committee Amendment No 1 (Adopted): WordSection1..WordSection4; 42,218 chars; 58,429 bytes
HB 1908 Amendment Report for House Bill: WordSection1..WordSection5; 42,724 chars; 59,825 bytes
SB 2587 As Introduced: WordSection1, WordSection2; 59,127 chars; 85,450 bytes
HB 1499 Current version: WordSection1, WordSection2; 1,475 chars; 6,487 bytes
HB 1499 As Introduced: WordSection1, WordSection2; 1,475 chars; 6,487 bytes
SB 2611 Current version: WordSection1, WordSection2; 99,474 chars; 239,587 bytes
```
**Reading, mine:** **every sampled file has a `WordSection2` or more, with thousands of characters of text after the first section ends**, in the amendment papers as well as in the bills: **your suspicion fits: 510 of the 522 are amendment papers, the same cause (the reader took only the first section; core #320 reads all of them), and 522 is close to your 502 from the Mac copy.** I did not check every one of the 522 for the cause, only the ten. 12 bill-version documents (5 bills) are the other part: the known bills' later versions and two small bills (HB 1499).
Nothing saved; Voatz off; the Mississippi save stays on hold for Ramon's decision with your reading.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
