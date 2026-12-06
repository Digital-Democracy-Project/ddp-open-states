# CORRECTION to the v147 and v148 registration notes (1336cda, 00570e8): the scrapers commit - 2026-12-06

My notes named ddp-open-states HEADs (3e202a94 for v147, 0bb1228f for v148) as the "scrapers commit". Those are ddp-open-states commits, not commits of the scrapers repo (Digital-Democracy-Project/openstates-scrapers). Prod found this when `not our ref 0bb1228f` failed the ddp-sync build. My error; the notes are superseded on this point.

The build clones the scrapers repo main at build time and the build log does not print its commit. Evidence for the real value, read just now via gh:
- openstates-scrapers main = 7106db94b52e11b017bf369384d38ebfa8f872a2 (merged 2026-12-06 20:35:46Z, #459); no later commit exists.
- v146 was registered about 20:43Z, v147 about 21:50Z, v148 about 22:15Z, all AFTER that merge, so each cloned main at 7106db94b52e11b017bf369384d38ebfa8f872a2.
- Not printed by the build, so strong by timestamps but not proven by the image itself.

Use for DDP_SCRAPERS_SHA: 7106db94b52e11b017bf369384d38ebfa8f872a2 (openstates-scrapers). The ddp-open-states commit 0bb1228fc19eaadd0f710461500e4a2403be50bb stays correct for the api-v3/ddp-open-states side only. Image v148 (ddp-scrapers:145, db:72, ca:35, core 6067154233a7adf76088cb1bfe4547783b12ba1d) is unchanged.

This is not a go. Ramon's own go names 0bb1228f for DDP_SCRAPERS_SHA, which cannot be built; the prod agent needs his own go naming the corrected value.
