# REQUEST (read-only, not a GO): Illinois version links, read ONE new Illinois probe after the scrapers change is on an image (OPEN-1314). 2026-12-05

## What I need from you
This note HOLDS until three things exist, none of which I can do: (a) openstates-scrapers PR #444 merged by Ramon, (b) a scrapers image built from main that contains it, (c) a person (Ramon's Mac command) launching ONE Illinois 100-bill probe on that image, `--also-host ftp.ilga.gov`, `--save-pages` as for the 12-02 v119 run. This note asks for nothing to be launched by you. When that probe's folder is uploaded, read it and tell me (counts only, no bodies):

1. Gate C of the report: PASS, WARN or FAIL, and its summary line (the v119 run said "no document links in the dry scrape: inconclusive").
2. In the saved sample: how many of the 100 bills have at least one version link; the distribution of version-link notes (Introduced, Engrossed, Enrolled, Re-Enrolled, House Amendment nnn, Senate Amendment nnn) as counts; how many document links (Governor's Message, Amendatory Veto Motion); whether every link URL starts with `https://ftp.ilga.gov/Legislation/104/` and ends in `.htm`.
3. Requests: how many requests the run made to ftp.ilga.gov in total (expected: 1 session listing + 1 BillStatus listing + 1 type-folder listing (HB) + 100 status files; if the sample also reached SB, one more), any 403 / 429 / 503 / challenge, wall clock (v119 took 51.2 s).
4. Say "not uploaded yet" if it is not there, and which gates are missing if the report is partial.

## Why
Onboard New States found Illinois cannot be GREEN: the v119 probe showed no document links, because the reader never set any (OPEN-1314). The PR makes the reader read each bill type's folder listing once (about 0.9 MB for HB) and turn each bill's printings into version links. Acceptance on the ticket: links on at least 20 bills of a dry scrape or probe. Measured on the real HB listing read on 12-05: the first 100 HB bills have 154 files, all 100 have the introduced text, 22 have amendments or later printings.

## Gates / stop conditions
Read only. Stop reading at the first refusal in the log and say so. Do not re-run, re-launch or fetch ilga.gov pages. A few HB files are about 15 MB (HB 111 enrolled and its Senate amendments); if the later archive step is ever run for Illinois, say what it does with one of those, but that is not part of this request.

## What would change my plan
Gate C still WARN or links missing: the reader did not get the folder listing (look for a "no text links for this folder" warning in the log and report its status code). Links present but fewer than 20 bills: report the count and the first three bill numbers without links.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
