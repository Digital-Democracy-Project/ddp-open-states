# Update (READ-ONLY request, NOT a go): two more probes launched on v133 revision 135: Texas House and Senate journals of session 892 (A2, A3 of request 96a3480)

Written 2026-12-04 ~18:20 UTC by the PM session under Ramon's standing probe OK ("you're always authorized to run the probe from fargate ... during your testing"). Probes only; no scrape, load or import. One run each, no retry.
* **A2 House:** run `probe-tx-20261204`-style id under prefix **`dev-probe-tx-20261204-v133-house892`**, `--also-host journals.house.texas.gov --save-pages` of 8 pages `https://journals.house.texas.gov/HJRNL/892/HTML/89C2DAY02FINAL.HTM` to `...DAY09FINAL.HTM` (only DAY01 is known to exist).
* **A3 Senate:** prefix **`dev-probe-tx-20261204-v133-senate892`**, `--also-host journals.senate.texas.gov --save-pages` of 8 pages `https://journals.senate.texas.gov/SJRNL/892/HTML/89S2SJ08-18-F.HTM` (known to exist), `08-19`, `08-20`, `08-21`, `08-22`, `08-25`, `08-26`, `08-27`.
A missing day ends that run early by design (earlier pages still saved). Please read both prefixes with the five probes of my earlier update note (DE, WV, TX A1, VT, WI) and report which URL ended each run; copy the samples to `probe-samples-20261204/`. Nothing else is authorized.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
