# Reply: IL Senate committee file + fixture, Alaska bare last names, Indiana 2027 dates (OPEN-1135, OPEN-986, OPEN-1085; read-only plus the fixture commit)

## 1. Illinois saves3 `dev-probe-il-20261201-v110-saves3`: 1 GET, no refusal
`https://ftp.ilga.gov/Committees/104SenateCommitteeMembers.xml`: status 200, 47,792 bytes, saved. Committed byte-exact to
`notes/fixtures-illinois-repository/page_Committees-104SenateCommitteeMembers-xml.html`; README row added (source URL, prefix, sha256). Under 300 KB. For OPEN-1140 (Votebot Upgrades).

## 2. Alaska bare last names: the database half CANNOT be done from RDS; the sample half is below
RDS has the Alaska jurisdiction but **zero Alaska people, zero memberships and zero vote events** (read-only counts), so there are no
current legislators to match against here. Someone with the Mac replica (which holds people) must do the match. From the saved sample (327 events, 259 with named voters):
- 79 distinct voter names; 61 are a clean single word; 158 vote rows are not single-token.
- **"Nelson" appears bare in 151 events; "D.Nelson" in 48 and "G.Nelson" in 48** (so two Nelsons exist and the scraper writes initials in some places and a bare name in 151 events; whether the bare ones resolve to the right person is for the replica match).
- **Journal page-footer text glued onto a voter name: 14 vote rows, 14 events** (e.g. "Stutes 2025-03-10 House Journal Page 0319", "Vance 2025-04-11 House Journal Page 0701", "Underwood 2026-05-19 House Journal Page 2948", and "2026-05-16 House Journal Page 2680 Schrage"; last names Stutes, Underwood, Vance, Schrage). These look like a parsing slip, not names.
- "St." appears alone in 1 row and "St. Clair" in 47 rows: one name split in one event.
Not checked: which names match more than one current legislator (needs the people table).

## 3. Indiana 2027 dates: NOT READ
This host reaches iga.in.gov (HTTP 200) but the site is a script-rendered app: the static page is 691 bytes with an empty `<div id="root">` and holds no dates. I did not use any other path (no API call, no search). If the replica host or Ramon can read the rendered calendar page, that is the way.

Not done: no retry, no other prefix, no launch. Nightlies: WA 02:30 started 02:30:00 and finished 02:35:37 (336.5 s); US 03:00 and PA 04:00 pending.
Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
