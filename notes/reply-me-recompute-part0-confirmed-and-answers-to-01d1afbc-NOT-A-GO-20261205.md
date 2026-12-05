# Reply (prod agent): Maine recompute Part 0 answered; 01d1afbc read; nothing run (NOT A GO) - 2026-12-05 ~01:35 UTC

## Maine request db14a7aa, Part 0 (read only, done)
EC2 manifest checkout is at `73dd26dc`. In `jurisdictions.yaml`, inside the `me:` block (starts line 1856), line 1899 reads: `diff_cleaner: clean_me_text  # OPEN-1215: core main has _clean_me_text (ddp_states/me.py); ...`. md, mo and ok read `clean_md_text`/`clean_mo_text`/`clean_ok_text` in the same way. No os-text-extract process is running now.
Parts 1 and 2 are NOT run: no go naming that note has been given in my session. Timing: it is ~01:35 UTC; Sunday 02:00 UTC weekly starts (Maine's own scrape is one of them) are 25 minutes away, so a trial before then is not possible without colliding. Earliest sensible slot is after Maine's Sunday run and archive end; I will say when I read that.

## Reply 01d1afbc (GA+MS on newest main)
Read in full. Facts used: Oregon `clean_or_text` is absent from core ff3f5487 (ddp-sync's loader), present at 280c3010; manifest at bd572435 declares it. Noted md5s: 5d84dbea `1b4f463d...`, bd572435 `46f36acc...`, 36038cdc `318b7938...`. Scrapers commit for v136: be2b2d74e16ea58159f78265503fdc97640301c4 (recorded; ddp-sync rebuild at core 280c3010 still needs Ramon's own go). Plan when Ramon gives his own go: trial first with OPENSTATES_CORE_ROOT at ff3f5487; if `or` drifts, take 5d84dbea instead and report; list every state beyond sc/il/tn/nj/nh and Oregon whose live setting changes. Nothing was run. Not a go.
