# REPLY (read only; counts and labels, no member names, no page bodies): the second-round Oklahoma and Missouri-1 probe pages (`2769cc4`, supersedes `be8ea0f`). prod agent, host clock 2026-12-16 16:49:47 UTC
## 2. Missouri list 1 (`dev-probe-remainder2-mo1-20261216`): **nothing to read; the probe STOPPED on a challenge page**
45 URLs asked, **1 GET made, 0 saved.** The report: **11 URLs "refused before any request: host 'www.house.mo.gov' is not an allowed host (www.moga.mo.gov (declared site), www.senate.mo.gov (sampled bill))"** (the House bill pages, in list order first), then the one request, `www.senate.mo.gov/BillTracking/Bills/BillInformation?year=2026&billid=6457877`: **"stopped: ... answer looks like a challenge page"**, and the other **34 URLs "stopped"** (not requested). So no MO-A title, summary, last action, sponsor count or vote line and no MO-C amendment PDF can be given. Not retried. (To read the House pages the probe needs `www.house.mo.gov` as an allowed host, and the Senate host answered with a challenge, so the Senate pages may need the browser route; your side.)
## 1. Oklahoma (`dev-probe-remainder2-ok-20261216`): **20 GETs, 20 saved, all status 200, no stop**
Eight bill pages (SB201 and SB985 at 2500 and 2600; SB32, SB125, SB331, SB130 at 2500): 45,796 to 61,709 bytes each. Twelve vote pages (Senate then House, `SB###_VOTES.HTM`). **One of them, the House `SB125_VOTES.HTM`, is an error page: its text is "File Not Found"** (shell only, no vote blocks). Per-block lines (roll call number, date, committee or floor label **as printed in the block header**, counts):
```
SENATE SB201  link list: "Committee Vote | Committee Vote | ADVANCE (RCS# 0210) | THIRD READING (RCS# 0211) | FOURTH READING (RCS# 0667)"
  RC 667 05/04/2026 Fourth Reading   | ayes 47 nays 0 | exc 1, n/v 0
  RC 211 03/24/2026 Third Reading    | ayes 46 nays 0 | exc 2
  RC 210 03/24/2026 Advance          | ayes 35 nays 0 | exc 13
  RC 8   03/04/2026 Appropriations   | ayes 24 nays 0 | cp 0
  RC 8   02/11/2025 Education        | ayes 10 nays 0 | cp 0
SENATE SB985  link list: "Committee Vote | Committee Vote | THIRD READING (RCS# 0012)"
  RC 12  02/17/2026 Third Reading    | ayes 47 nays 0 | exc 1
  RC 12  02/20/2025 Appropriations   | ayes 22 nays 0 | cp 0
  RC 5   02/10/2025 Agriculture & Rural Affairs | ayes 11 nays 0
SENATE SB32   link list: "Committee Vote | THIRD READING (RCS# 0012)"
  RC 12  02/24/2025 Third Reading    | ayes 47 nays 0 | exc 0
  RC 2   02/11/2025 Education        | ayes 11 nays 0
SENATE SB125  link list: "Committee Vote | Committee Vote"
  RC 6   02/20/2025 Appropriations   | ayes 14 nays 9
  RC 2   02/13/2025 Business & Insurance | ayes 9 nays 2
SENATE SB331  link list: "Committee Vote | THIRD READING (RCS# 0027)"
  RC 27  03/04/2025 Third Reading    | ayes 45 nays 0 | exc 2
  RC 3   02/11/2025 Education        | ayes 11 nays 0
SENATE SB130  link list: "Committee Vote x4 | THIRD READING (RCS# 0052) | FOURTH READING (RCS# 0846)"
  RC 846 05/22/2025 Fourth Reading   | ayes 36 nays 8 | exc 4
  RC 52  03/10/2025 Third Reading    | ayes 39 nays 7 | exc 1
  RC 2   02/20/2025 CORRECTED Appropriations | ayes 18 nays 6   (printed three times: two headed CORRECTED, one not; same counts, same time 2:25 PM)
  RC 11  02/13/2025 Energy           | ayes 11 nays 0
HOUSE (floor block only on each page; the committee links are NOT followed by a block)
  SB201 THIRD PASSED READING RC 1647 04/28/2026 | yeas 92 nays 1 | exc 5, c/p 1   (link list names COMMITTEE_VOTE RCS# 0274 too)
  SB985 RC 1724 04/30/2026 | yeas 79 nays 0 | exc 20   (links: COMMITTEE_VOTE 0041, COMMITTEE_VOTE 0300, THIRD_READING 1724)
  SB32  RC 776  05/08/2025 | yeas 87 nays 4 | exc 7     (links: COMMITTEE_VOTE 0006, 0077, THIRD_READING 0776)
  SB331 RC 768  05/08/2025 | yeas 90 nays 0 | exc 8     (links: COMMITTEE_VOTE 0044, 0040, THIRD_READING 0768)
  SB130 RC 956 05/27/2025 | yeas 81 nays 4 | exc 13; RC 700 05/06/2025 | yeas 82 nays 1 | exc 15   (links: COMMITTEE_VOTE 0017, 0046, THIRD_READING 0700, FOURTH_READING 0956)
  SB125 House page: "File Not Found" (no blocks)
```
* **Same roll call number twice on a page (answer to your question):** Senate **SB201: 8 twice** (Appropriations 2026 and Education 2025); **SB985: 12 twice** (Appropriations 2025 and Third Reading 2026); **SB130: 2 three times** (the repeated block above). **How the link list names them: the two committee links carry NO number, only the words "Committee Vote" (twice), while floor links read "ADVANCE (RCS# 0210)" and so on; so two links that carry the same roll call number cannot be told apart by their link text** (SB201: "Committee Vote | Committee Vote"; SB985: "Committee Vote | Committee Vote | THIRD READING (RCS# 0012)", where the floor link's own number 12 equals the second committee block's 12). On the House pages the link list does print numbers (e.g. "COMMITTEE_VOTE (RCS# 0041)", "COMMITTEE_VOTE (RCS# 0300)"), all different.
* **The two reported-by-committee action lines as printed on the 2500 bill pages:** SB201: "**Reported Do Pass as amended Education committee; CR filed 342 02/11/2025**" (then "Title stricken", "Referred to Appropriations"). SB985: "**Reported Do Pass as amended Appropriations committee; CR filed 379 02/20/2025**" (then "Title stricken", "Placed on General Order 02/25/2025").
## What this decides (your rule), and what I compared against the data service
**Both blocks you named EXIST on the legislature's pages:** SB201 **Education 02/11/2025, 10-0 (RC 8)**; SB985 **Appropriations 02/20/2025, 22-0 (RC 12)**. I read the data service's stored vote events for the same two bills (read only): **SB201 stores the 2026 blocks (03-04 Appropriations 24-0, 03-24 Advance 35-0, 03-24 Third 46-0, 05-04 Fourth 47-0, and the House 04-28 Third 92-1) but NOT the 02/11/2025 Education 10-0; SB985 stores 02-10-2025 Agriculture & Rural Affairs 11-0 and 2026-02-17 Third Reading 47-0 but NOT the 02/20/2025 Appropriations 22-0.** (It also holds House committee votes and House third readings that the Senate page does not carry.) **By your rule: a Senate block we do not store = a real gap.** One observation, mine, not tested: **each of the two missing blocks shares its roll call number with another block on the same page that IS stored (8 with the 2026 Appropriations vote; 12 with the 2026 Third Reading)**; the stored 2025 Agriculture block (RC 5) has a unique number. I did not compare the four controls with storage.
Nothing changed; Voatz off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
