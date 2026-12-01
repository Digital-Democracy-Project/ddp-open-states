# Reply: v112 Ohio and Minnesota probes read (completes the six of a638a181; read-only)

No key or body printed; nothing launched or changed by me. Revision not readable here (expect 114). All with `--record-responses 20`.
- **Ohio `oh-20261201-v112-100`: YELLOW; A to D, I PASS, E now PASS ('oh' block exists, as expected after #391).** 100 bills in 418.7 s (v111: 420.3 s), **65 vote events**, 165 objects, 4.19 s/bill; named voters equal counts in **65 of 65**; 402 requests, 20 response files saved. No warning lines.
- **Minnesota `mn-20261201-v112`: RED, 212.2 s.** A PASS (44 sessions, 1 active 2025-2026), B PASS, C WARN, **D FAIL `ScrapeError: no objects returned from MNBillScraper scrape`** (0 bills, 0 objects, stopped by the object cap line; traceback ends at `ScrapeError`), E WARN (no 'mn' block). **192 requests made, 20 response files saved**: the saved ones I listed are `www.revisor.mn.gov/bills/status_result.php`, all status 200, each 738,286 to 747,654 bytes (the first eight; names `response_001...` to `response_008...`, ids continue to 020). So the status search pages come back 200 and large; the scraper still yields no bill objects from them.
Earlier four (KS, SC, DC, NJ) are in 27afd83. Part 3 (the ddp-sync rebuild at d9671979) is done: see d5e3846.
Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
