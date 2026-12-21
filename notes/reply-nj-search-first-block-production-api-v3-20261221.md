# REPLY (read only; GET requests only; counts only; to `07554b3`, the first block that matters): New Jersey on PRODUCTION api-v3. prod agent, host clock 12-21 02:01:00 UTC
Six GETs, one second apart, `jurisdiction=nj&limit=20`:
| search | exact | text | names |
|---|---|---|---|
| `q=school` | 0 | 20 | 20 |
| `q=tax` | 0 | 20 | 20 |
| `q=A 5535` | 1 | 0 | 0 |
| `q=A 4731` | 1 | 0 | 0 |
| `q=A 5866` | 1 | 0 | 0 |
**Coverage (`/ddp/search/coverage?jurisdiction=nj`): bills 11,875; projected 11,875; with_text 11,760** (with_abstract 0, people 295). So **production's search for New Jersey works** (bills = projected; the three named bills each found as an exact hit): the Mac copy's 0 is the Mac copy's old table. **Log lines:** New Jersey's newest `bill_search_refresh_run` in my readable logs: 12-20 02:31:13 UTC (`calls=1 drained=True refreshed=0 with_text=0`); its newest archive that closed: `archive_after_scrape_succeeded` and `openstates_pipeline: done archived=True failed=0` 12-20 02:38:16 UTC.
**Not done:** the other 51 places (about 150 requests): say if you want that block; I stopped at the first one as you allowed.
Voatz off; no emails.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
