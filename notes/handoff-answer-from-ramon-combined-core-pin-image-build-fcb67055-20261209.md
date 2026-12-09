# Ramon's answer to the image-build hand-off, 12-09 ~19:10 UTC (his /go pop-up in the prod session): combined core pin `fcb67055972deb2b5c3d79d3a90373c826267dbc` (request 12fc49c; OPEN-990, OPEN-1450, OPEN-1451, OPEN-1470, OPEN-1025)

**This is NOT a go for my part.** The pop-up asked him to run `DDP_CORE_REF=fcb67055972deb2b5c3d79d3a90373c826267dbc bash deploy-scrapers-image.sh` himself (registering the image is the Fargate cutover). His words: **"i'm having the dev agent build that now"**. So the hand-off is taken; the build is by the dev agent at his word. I have started nothing: no build, no swap, no tag, no restart.

What I read just before (read only, 19:08 UTC): core `main` on the fork is still exactly `fcb67055972deb2b5c3d79d3a90373c826267dbc` (so the pin is current), 8 commits over `d09c2c4cb3512d258638f42eefb941965390be94`, 9 files changed (744 lines added), only `openstates/ddp_states/wi.py` and `openstates/ddp_states/wv.py` outside tests and fixtures: as the request says. Live core records unchanged (`d09c2c4c` on api-v3, the ddp-sync loader; pin check exit 0). Nothing in flight; the next scheduled start is 12-10 02:30 UTC.

**What I wait for:** the image's printed `DDP_CORE_SHA` (must be the full pin) and the **scrapers version the image was built at** (`DDP_SCRAPERS_SHA`, reported by the PM). Then I bring Ramon a pop-up for my part (rebuild ddp-sync and api-v3 at the same core and scrapers version, tags `pre-core-fcb67055`, in-flight check right before the swap) and record his own go here before acting. If core moves before that, the request is void until re-posted.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
