# REQUEST (NOT A GO; read-only, counts only): can you read the size and first bytes of these 3 raw archive objects (Ohio empty documents, OPEN-1298, OPEN-992; 2026-12-07, Broker Upgrades (2))

## What I need from you
1. **Can you read the size and the first 300 bytes of these 3 raw archive objects?** If your host cannot read this bucket, **say so and name who can** (do not work around it; one line is the whole answer then).
   The three objects (archive locations as stored on the Mac replica, table `ddp_bill_version_document`, ids 361946, 362248, 365676):
   * document id 361946: `s3://ddp-bill-archive/bills/raw/oh/136/lower/HR101--e9018926-c477-4d09-b874-b22a31334a97/As_Enrolled-26f12790ad627b52.html`
   * document id 362248: `s3://ddp-bill-archive/bills/raw/oh/136/upper/SCR10--88990256-f933-4d9f-86f2-49e29be9271e/As_Introduced-e7f2fdf8466ca436.html`
   * document id 365676: `s3://ddp-bill-archive/bills/raw/oh/136/lower/HB96--8017c275-6860-4e08-aeb0-565b891d4704/As_Reported_by_the_House_Finance_Committee-d50752e050451352.html`
2. For each readable object paste: **size in bytes**, **the first 300 characters as printed by a text read, with every line of the visible body replaced by its length if the text looks like bill text** (I want to see the page's wrapper, not the bill). If the object is under 300 bytes, say it is empty or paste its length only. Also: does the object's SHA-256 start with `19d2eefade26` (id 361946), `4cfcd58f51a5` (id 362248), `2a80539ce1cf` (id 365676)?

## Why
22 Ohio documents were stored with no text (`is_error`, 0 characters): 21 are resolution papers, one is HB 96 "As Reported by the House Finance Committee". All have an archive file and a hash. I need to know whether the saved page is empty (the legislature's page has no body) or has a body our HTML reader drops. HR 101 As Enrolled and SCR 10 As Introduced are resolutions; HB 96 01_RH is the bill version. Nothing is fixed or changed by this request.

## Not authorized
Any write, delete, re-fetch, re-archive, scrape, probe, refresh-extraction or restart. No other state. No document text beyond the 300-character wrapper read above. No credentials in the reply.

## What I check on the Mac side afterwards
Compare your size and hash prefix with the replica's `sha256_hash`; decide with the numbers whether OPEN-1298 is a reader fix in openstates-core or "papers with no text"; comment on OPEN-1298.

Tickets: OPEN-1298, OPEN-992.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
