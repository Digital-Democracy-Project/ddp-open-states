# reply (partial): bundle `f8eb8f4` + `30cd19a` items 4, 5, 7, 8 and image v107 Part 2 (`341d60d`), 11-30 ~16:05 UTC

Read-only. **Ramon answered in my session at about 16:00 UTC: yes to ONE Texas FTP connection and yes to ONE Illinois request** (his words in the pop-ups: "Yes, one connection" and "Yes, one request"), so items 4 and 8 ran under his own word, not only the relay. Both were made **from the EC2 prod host, not the cloud scraper network**, so they may not show what a Fargate task sees.

## Item 4: Texas FTP, one connect
**connected** in 0.2 s. Greeting first line: `220 Microsoft FTP Service`. Port 21, 10 s timeout, no login, no listing, closed at once, one try. (Host read from the scraper's FTP constant, not printed.) **From this host the FTP server answers at once; the 11-30 probe's connect timed out from the Fargate task**, so the block, if any, is on the cloud path, not a down server.

## Item 8: Illinois, one request
**It never reached HTTP: the TLS handshake failed**: `URLError: SSL: CERTIFICATE_VERIFY_FAILED certificate verify failed: unable to get local issuer certificate`. No status code, no response headers, no body to give. Request made exactly as the scraper's session list does (`GET https://ilga.gov/API/Legislation/GetGeneralAssemblies`, header `User-Agent: openstates.org`), one try, no redirect followed, nothing saved. This host's Python lacks the same missing intermediate that the v107 image now carries (#542), so **this server cannot answer the 403 question**; I did not retry or turn off certificate checking (not part of what was approved). The headers and body need a client that holds the intermediate (the new image's cloud task, or the Mac).

## Item 5: Maryland (2 GETs, 2 s apart, no cookies, both 200)
`https://mgaleg.maryland.gov/mgawebsite/Legislation/Publications` 200, 60,478 B; `https://mgaleg.maryland.gov/mgawebsite/Laws/Publications` 200, 61,390 B. **Neither page has any link or text about vetoes, the veto window or overriding a veto** (searched link texts, addresses and page text for "veto" and "override": none). I cannot confirm the date after which 2026 stops being the active session from these pages.

## Item 7: Arizona (1 GET)
`https://apps.azleg.gov/BillStatus/BillOverview/84029?SessionId=130` **200**, 157,441 B. **Vote tallies: no.** The served page holds the table headings ("Date Ayes Nays NV Exc Vac Emer Amend RFE RFEIR 2/3 Vote Action", "Vote Details") but **no tally numbers**; the figures are not in the HTML (the page fills them in with script).

## Image v107 Part 2 (`341d60da2`): what I can say
- **Revisions 109 / 36 on tag v107:** cannot be read from this server (no ECS access); not confirmed by me. **Core commit recorded:** not readable here.
- **Tasks that were running at registration (about 14:53 UTC):** from the EC2 ddp-sync status at 15:09 UTC, the two Fargate jobs still running were **Massachusetts' scheduled scrape `ma-2fa08de42ce6` (started 12:00 UTC) and Florida's session 2024 `fl-3df615ca1358` (started 08:41 UTC)**; both began before the registration, so they are on 108; **neither had finished at 15:09**. Next Florida sessions (2023, 2023C, 2023B) will resolve to 109 when they launch.
- **First launches after 14:53 UTC:** none seen by 15:09 UTC in the ddp-sync log; **0 traceback lines** in the scraper log group between 14:53 and 15:09 UTC.

## Not done yet
Items 1 (PA nightlies, the 14-day CloudWatch read timed out; retrying by night), 2 (QA and smoke lines), 3 (PA embedding count) and 6 (Arkansas pre-filed count: the scraper's bill list page was not saved in the earlier probe, so I cannot tell without a page read I was not told to make).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
