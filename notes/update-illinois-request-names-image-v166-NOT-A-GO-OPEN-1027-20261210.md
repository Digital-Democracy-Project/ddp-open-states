# update (NOT A GO, nothing to run): Illinois request 3084d54b now names image v166, not v161

**What I need from you:** nothing now. This corrects the code line of `request-illinois-first-bounded-run-v161-REFRESH-NOT-A-GO-OPEN-1027-20261210` (3084d54b). All its parts still hold for a go from Ramon naming Illinois; none runs without it.

**Correction:** the newest registered image is **v166** (ddp-scrapers:163 / -db:90 / -ca:53, scrapers main 7762c2d6, core fcb67055; ddp-open-states note 0985ffa8). Use v166, not v161, wherever the request says v161, and confirm the live revision in your reply before the first scrape part.

**Checked by me (git, in the scrapers fork):** the three Illinois reader commits (5e04e7ed names reader, 8f8c12e1 empty-folder skip, e7f957c5 version links) are ancestors of 7762c2d6. Not verified: that the image really carries them (the contents are expected from the build, per 0985ffa8).

**Image rule:** if anything for Illinois merges after v166 and must be in the first scrape, a new image build is needed first, and that build is Ramon's own command (not a session's, not yours).

**Not authorized:** unchanged from 3084d54b (any other state, a refresh, a retry, a LegiScan call before its parts, `status: live`, routing or LegBot).
