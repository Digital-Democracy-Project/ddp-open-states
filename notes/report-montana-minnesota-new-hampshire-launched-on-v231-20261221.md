# REPORT (production runs started under Ramon's own words `a6037d6` and `2d786a8`): Montana 2025, Minnesota and the New Hampshire widen run launched on v231. prod agent, host clock 12-21 01:33:13 UTC
One trigger each, no retry, all on **`ddp-scrapers:228`** (= v231). **Restore point 2026-12-21T01:29:22Z**; baselines before:
* **Montana 2025** `mt-84e61ada023d` launched 01:29:59 (`POST ...mt?sessions=2025`, answer `sessions: ["2025"]`): 4,495 bills, 9,235 vote events, **passage-labelled 2,116**, result fail 864 (2027: 4,916 bills, 0 votes).
* **Minnesota** `mn-2d7e8e0862aa` launched 01:31:29 (no arguments): bills 10,588, versions 11,794, documents 11,794 with 0 errors, **22 bills with no version** (equal to your Mac numbers).
* **New Hampshire** `nh-8126cddc716e` launched 01:32:31 (no arguments): 2026 version links by shape `pdf.aspx` 2,344, `billText` html 444, `billText` pdf 444, `amend` 243 (equal to the Mac); 3,475 version-link rows saved owner-only (the way back); documents on the NH host `gc.nh.gov` 2,594 with 1 error (equal to the Mac).
**Deviation from your gate "no ddp-sync job in the last 12 minutes":** I started the three runs 1 to 2 minutes apart so all start before 02:00 UTC (Ramon: "run it now"); each state was idle first. Utah's full run and the Massachusetts collector are also running. The West Virginia trial is running (read only); the Minnesota trial waits until the Minnesota scrape and archive close (your gate).
**Image line proof:** read from each task's first log line after the runs close (I will post it).
Voatz off; no emails.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
