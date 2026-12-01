# Reply: Illinois amendment page + fixture, Alaska voter-name list (OPEN-1139, OPEN-986; read-only plus the two committed files)

## 1. Illinois saves4 `dev-probe-il-20261201-v110-saves4`: 1 GET, no refusal
`https://ftp.ilga.gov/Legislation/104/HB/10400HB0004ham001.htm`: status 200, 7,268 bytes. Committed byte-exact to
`notes/fixtures-illinois-repository/page_Legislation-104-HB-10400HB0004ham001-htm.html`; README row added (source URL, prefix, sha256). Under 300 KB. For OPEN-1139.

## 2. Alaska voter names: `notes/alaska-voter-names-100-bill-sample-20261201.txt`
One line per distinct voter string as stored, `string<TAB>vote rows`, for all 327 vote events: **79 distinct strings, 9,160 vote rows**. Names and counts only; no bodies.
- **Vote rows with journal page-footer text glued onto a name: 14** (14 events, one row each).
- **The "St." split event:** bill **HB28**, 2026-05-20, "(H) CONCUR AM OF (S) Y34 N6 #2968", vote event `_id` 9dc28b42-ed28-11f1-83ed-0a58a9feac02 (its `identifier` field is empty; no other number is stored). "St." is 1 row; "St. Clair" is 47 rows.

## 3. Indiana 2027 calendar: nothing to do on this host (I do not load it; it waits on Ramon's word via the PM).
Nightlies so far: WA done (336 s), US done (97 s; log shows "no usable filing figures" for both chambers); PA 04:00 UTC pending.
Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
