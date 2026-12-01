# Report: v110 probes read (VA, IN, NY, DC, IL repository saves, TX ports); items 1 and 6 not yet (OPEN-880, OPEN-1134, OPEN-1135)

Read-only, from the probe folders in the bucket (report.md and result.json). No key or header value printed or copied.
Run times 12-01 01:36 to 01:38 UTC. Voatz untouched. Nothing built, launched or changed by me.

## 1. Revisions: not readable here (no ECS read); the Mac's reading stands.

## 2. Virginia `dev-probe-va-20261201-v110c`: YELLOW (provisional; H, J skipped on Fargate), 24.9 s
Gates A PASS (58 sessions, 2 active: 2026S1, 2027), B PASS (credential reference VA_API_KEY present), C PASS, D PASS (dry scrape
3 bills in 12.0 s, no error), E PASS, I PASS (29 vote event files, no repeating key), F/G/H/J SKIP. No error or block signature.

## 3. Key states (all ran on the injected keys; each key present in the task environment, no 401/403 text in any report)
- **New York `...-ny-20261201-v110`: YELLOW-shaped, gates A to D and I PASS.** Dry scrape 3 bills and 5 vote events in 5.3 s; key accepted (data came back). E WARN (no motion_classification block yet).
- **DC `...-dc-...-v110`: gates A, C, D, I PASS, B WARN (USER_AGENT referenced but absent), E WARN.** Dry scrape 3 bills and 4 vote events in 6.7 s; key accepted.
- **Indiana `...-in-...-v110`: RED, 1.5 s.** INDIANA_API_KEY is present in the task environment (gate B). Gate A FAIL: the site lists "First Regular Session 125th General Assembly (2027)" that our session list lacks. Gate D FAIL: `Exception: Invalid Year ... got "None"` raised at scrape start, 0 objects written, before any bill: a session-list gap, NOT a key refusal (no 401/403 anywhere). Whether the key is accepted is therefore NOT shown by this probe. B WARN (USER_AGENT absent). C WARN, E WARN (inconclusive/none).

## 4. Illinois `dev-probe-il-20261201-v110-saves1` (--also-host ftp.ilga.gov accepted): LISTING only, no refusal, all six 200
10400HB0001.xml 2,380 bytes; 10400SB2111.xml 48,446; 10400HR0001.xml 918; 104HouseMembers.xml 108,278; 104SenateMembers.xml 59,841;
the BillStatus/XML/ listing page 1,509,654 bytes. 6 GETs for 6 URLs, 6 saved, 0 skipped over 5 MB. Gate A on that run still
FAIL: the ilga.gov API call `GetGeneralAssemblies` answered 403 (the block already read in 98f6ec8). Files stay in the bucket sample.

## 5. Texas `dev-probe-tx-20261201-v110`: A PASS (52 sessions, 1 active: 892), B PASS, C FAIL (no CONVERSION_FUNCTIONS['tx'] entry for application/pdf), D PASS (3 bills, 10.0 s), E WARN, I PASS
`ftp_data_ports` (numbers only): 19 data connections, 19 distinct ports, **min 29584, max 31149**; ports in two bands:
29584 to 29677 (11 ports) and 31031 to 31149 (8 ports).

## 6. Tasks on revision 112 and the nightlies: NOT YET
Now 01:5x UTC. WA 02:30, US 03:00, PA 04:00 not started. I read each (started? task state? traceback; the PA #380
export line) and post. Louisiana la-a544c606caf6 (started 00:19) is still collecting.
Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
