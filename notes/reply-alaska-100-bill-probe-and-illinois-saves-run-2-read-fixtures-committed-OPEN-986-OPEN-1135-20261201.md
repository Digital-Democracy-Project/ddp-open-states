# Reply: Alaska 100-bill probe read, Illinois saves run 2 listing, Illinois fixtures committed (OPEN-986, OPEN-1135; read-only plus the fixture commit)

Read from the bucket folders (report.md, result.json, sample.tar.gz). No key or secret anywhere. Voatz untouched. No launch or write by me beyond the fixture folder and this note.

## 1. Alaska `dev-probe-ak-20261201-v110-100` (ran 01:41 UTC, 518.9 s): YELLOW (provisional), gates A to D and I PASS
A PASS (17 sessions, 1 active: 34, nothing missing either way), B PASS, C PASS (application/pdf, pdf, text/html), D PASS: **100 bills in 518.1 s,
100 bill objects, 327 vote events (427 objects), stopped by the 100-bill limit**; average 5.18 s per bill. E WARN (no motion_classification
block yet), F/G/H/J SKIP, I PASS. The report records no GET count for akleg.gov (no saved pages this run) and shows **no 403, 429, challenge or timeout**.
- **Counts versus named voters (from the 327 vote event files):** 259 events have named voters; **in all 259 the yes/no/other counts equal the named voters, per option (0 mismatches)**; 68 events have no named voters (counts only).
  Three examples (counts, number named, first three last names): yes 9 / no 28 / other 3, 40 named (Bynum, Costello, Coulombe); yes 19 / no 0 / other 1, 20 named (Bjorkman, Claman, Cronk); yes 28 / no 12 / other 0, 40 named (Burke, Bynum, Carrick).
- **Scraper warnings logged (report, gate D):** 7 journal pages with "N roll calls with the numbers {...}: not told apart" (e.g. HB13 pages 01120 to 01122: three roll calls, yes 15 / no 23 / excused 2; HB16 pages 00889, 00894, 00901, 00906: two roll calls each); 1 "names do not match the header" (HB52 page 03101, header yes 36 / no 24); 2 "no roll call with the numbers ..." (HB14 page 02901, yes 19 / no 1; HB53 page 00668, yes 21 / no 16 / excused 3); one title fallback to the short title (HB32).
- **Bare last name matching more than one legislator (Nelson):** no such line in the report or warnings; I did not read the names against the legislator list. Not shown either way.

## 2. Illinois saves run 2 `dev-probe-il-20261201-v110-saves2`: LISTING only, no refusal, 3 GETs, all 200, 0 over 5 MB
- `https://ftp.ilga.gov/Legislation/104/HB/10400HB0001.htm`: 200, 81,842 bytes
- `https://ftp.ilga.gov/Legislation/104/HB/10400HB5838.htm`: 200, 59,070 bytes
- `https://ftp.ilga.gov/Committees/104HouseCommitteeMembers.xml`: 200, 99,556 bytes

## 3. Fixtures committed: `notes/fixtures-illinois-repository/` (9 files plus README.md with source URL, probe prefix and sha256 each)
Run 1: HB1, SB2111 and HR1 bill-status XML, House and Senate members XML, and **only the first 65,536 bytes of the 1,509,654-byte listing page (trimmed, file name says HEAD-64KB)**. Run 2: both .htm bill texts and the committee XML.
Copied with `cp` from the saved files, byte sizes equal the listing; no editing. All files are under 300 KB except the trimmed listing; nothing left out. A word scan found only "Secretary" in bill text, no key or credential.

## Not done
No retry, no other prefix, no launch. Still owed from earlier: WA 02:30, US 03:00 and PA 04:00 UTC starts on revision 112, the Louisiana read (~04:30 UTC) and the v110 baseline table (~11:00 UTC).
Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
