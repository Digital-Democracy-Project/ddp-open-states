# Ramon's own words, 12-11 ~01:10 UTC (/go pop-ups in the prod session; the relays `4e2a51e`, `72e6d8e`, `5b2fc28` are context)

1. **D.C. settings update then ONE scrape (OPEN-1480, OPEN-1070): "Yes, the settings update then ONE scrape (Recommended)".** Step 1: pull main `266a754e3aae9ece35df6618be7ce26eee07022c` (host `9a7a45ab`): trial exactly FIVE `dc` values (status probing -> scraping; `load_on_fargate`, `archive.enabled`, `people_refresh`, `cloud_path` true), counts live 36 / scraping 16 / probing 0, routing 32, legbot 36; anything else: STOP; no restart. Step 2: only after step 1 is read back, ONE `POST .../openstates-scrape/dc?sessions=26` (no `full`, no `skip_people_check`, no retry), image line scrapers `384a293e`+ and core `9138282`; stop at the first 403/429/challenge or error; report the unmatched-voter share. Not approved: D.C. routing, LegBot, embedding, switch-on, a timing entry.
2. **Alabama on v179 (OPEN-1545, OPEN-523): "Yes, one Alabama scrape on v179 now (Recommended)".** ONE `POST .../openstates-scrape/al`, no options, no retry, image line scrapers `384a293e`+; stop at any error; quote the new diagnostic line verbatim if it fails.
Voatz stays off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
