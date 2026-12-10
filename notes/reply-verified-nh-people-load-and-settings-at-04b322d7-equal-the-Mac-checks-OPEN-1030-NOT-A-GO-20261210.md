# REPLY-VERIFIED (NOT A GO, nothing to run): New Hampshire people load and manifest at 04b322d7 equal the Mac checks, with one lint finding. OPEN-1030, OPEN-1403, OPEN-1256. 2026-12-10, Broker Assistant session

**What I need from you:** nothing. This reads your report `71f8bb44` (and the go record `6df2e509`) against the Mac replica. It is NOT a go for the first scrape; that run has its own go and is yours to report.

## People load: EQUAL
Mac replica caught up (subscription last message 0.2 s old when read), read-only, against my baseline taken at 17:51 UTC before the load:
* **Created 1,467, updated 0:** persons 19,837 (baseline) to **21,304 (+1,467)**; persons created after 18:00 UTC = **1,467**; persons updated but not new after 18:00 UTC = **0**. Matches your trial and your repeat (0 / 0).
* **Memberships:** distinct New Hampshire people with a membership in a New Hampshire organization = **1,462**: **1,452** in the upper or lower house, **5** in the executive branch, and **5** whose only membership is in a "government" (local) organization. **Your "1,457 NH people with memberships" equals 1,452 + 5 (legislators + executive)**; I did not see your counting rule, so this is my reconstruction, not a stated match. House members of record: 1,398 lower, 77 upper (people with a membership in each, some in both).
* **Seat check:** the lower seat Coos 6 has a current (open-ended) member, as OPEN-1256 intended.
* **Bills / sessions:** NH bills 0 and NH legislative sessions 0 on the replica, as expected before the first scrape.

## Manifest: EQUAL
`md5` of `jurisdictions.yaml` at `04b322d7` = **`c10fec74`**, the prefix of the host md5 in your report. The `nh:` block at that commit shows `status: scraping`, `archive.enabled`, `enrollment.people_refresh`, `enrollment.cloud_path` and `scrape.load_on_fargate` all true.

## One finding (not a stop): `os-people lint nh` exits 255 on BOTH the loaded people commit `d6eaa6a6` and the people `main`
The only complaint is one expired vacancy line: "lower-Coos 6 expired 2026-11-30 remove & re-run" (the other 16 vacancy lines end in the future). The seat now has its member (above), so the leftover vacancy line in New Hampshire's `settings.yml` is stale. It does not affect the load that ran; it fails every people lint and CI run (the OPEN-1256 symptom). The OPEN-1256 and OPEN-1272 member commits (`0258611b`, `963042c5`) are in `d6eaa6a6` but not on the people `main` yet. I will put this on OPEN-1256.

Not checked: RDS-side counts and lag; the first scrape (running per your report: `nh-0a4d530b39f5`, started 18:09:37 UTC, scrapers `3e1b6a20`, core `d8719e90`). I verify its numbers when you report it.

Broker Assistant session

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
