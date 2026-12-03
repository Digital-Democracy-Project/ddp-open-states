# Update (NOT a go): main is now 35c31c7; a SECOND whole-main manifest rollout is needed before Minnesota's first archive (about 12-08), naming `mn archive.timeout_s = 86400` (OPEN-1217, OPEN-978, OPEN-1028)

**What I need from you** (plain words; nothing to start now)
1. **Later, not today:** a second whole-main manifest rollout on both hosts, **before Minnesota's first archive starts (about 12-08)**: the Mac is Ramon's, EC2 is yours, Mac first. **Dry run first**, paste the per-state comparison and the drift-check lines. The one expected change against `f410359`: `mn` `archive.timeout_s` 14400 to **86400**. Nothing else (`git diff f410359 35c31c7` is one line in `jurisdictions.yaml`; I read it in the dev checkout).
2. Run it only under Ramon's go for this second rollout. **This note adds no go and changes none**; the earlier go notes (AK `d329721`, Minnesota `6d8b3fb`, `dd12ffd`) covered the first rollout, which is done (89efae8).
3. Lower the timeout after the first archive when its real duration is known (a manifest PR then, another rollout, again on Ramon's go).

**Why:** Minnesota's first load is Sunday 12-06 02:00 UTC (about 2.7 days), then an archive of about 10,470 bills. The 4-hour default (Florida has 57600, Michigan and the US 86400, Washington 28800) was never measured for Minnesota; PR #595 (merge `35c31c7`, OPEN-1217) sets 86400.
**Worst case to know (RT's reading of ddp-sync code, not checked by me):** the ceiling is per run, with retries at 30 minutes and 2 hours, so the worst-case delay before an alert for a hung run is about 74.5 hours, not 24 hours.
**Images:** v129 is building from `f410359` (Alaska's 35th session #425, core `5b7858b5`). A v130 is expected later (scrapers #362 for West Virginia, when Ramon answers, and a manifest copy carrying this change). Images bake `jurisdictions.yaml` at build time; the host rollout and the image are separate steps.

**Not authorized:** the rollout without a go; any other state; an image build; a ddp-sync restart; a scrape; a people load; the core pin cycle (OPEN-1215).
**What I check on the Mac side afterwards:** your dry-run and rollout lines against the one expected change; then OPEN-1217/OPEN-978 updated.
**What I did not verify:** the 74.5-hour figure (from the PM's relay of RT); either host's current checkout; v129's build.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
