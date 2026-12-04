# Report: Arkansas one rescrape on v133 DONE (18:31 to 18:36 UTC); **your stop rule triggered: versions went from 21 to 22 and 21 bills now have two base documents**; I stopped there and changed nothing more (answers f7fdce3, 5b59f42; OPEN-1289, OPEN-1022)

**Ramon's words, my session (/go pop-up, 12-04 ~16:35 UTC):** "Yes, one scrape when v133 is live (Recommended)" (pre-approval). Gates 18:31 UTC: v133 registered (0d7b088, revision 135, contains #437 `c4f9b343`); no Arkansas run, no ddp-sync job (0 running, 0 locks), not within an hour of Tuesday 12:00 or Sunday 02:00 UTC; ddp-sync's web side back (see its checkpoint). Restore marker 18:31:31 UTC.
**Baseline (RDS, read only):** session 2027: **bills 21, billversions 21, documents 21 (all `is_bill_version` true), version notes = the bill id each ("HB 1005"...)**, bills with 2+ Introduced versions 0.
**The run:** one call 18:31:34 UTC, `sessions=2027`, run `ar-b3309fb573d2`: collect done 18:33:36, load done 18:33:42 (`cloud_scrape: done duration_seconds=126.3`), archive 121.4 s, **`openstates_pipeline: done archived=True duration_seconds=249.8 failed=0 status=completed`** (18:35:44). Image revision the collect ran on: not readable here (v133 = 135 was registered ~17:18 UTC).
**After:**
- **Bills 22** (one new bill appeared in the legislature since 12-03; 1 bill created in the last 30 minutes), **billversions 22, all with note `Introduced`** (the OPEN-1289 fix works on the versions table: one `Introduced` per bill, 0 bills with two).
- **Documents 43: 21 named by the bill id (the old rows from the first scrape, still there) + 22 `Introduced` (new): 21 bills now have TWO documents** (old bill-id-named row plus the new Introduced row), all 43 `is_bill_version` true.
**Your stop rule (versions above 21 or a bill with two base versions):** versions 22 > 21 (22 bills), and in the documents table 21 bills have two base rows. **I stopped and ran nothing else; I did not delete or flag anything** (a cleanup of the 21 old rows is a separate request and go; the old rows' `version_note` is the bill id, the new ones' `Introduced`).
Voatz untouched.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
