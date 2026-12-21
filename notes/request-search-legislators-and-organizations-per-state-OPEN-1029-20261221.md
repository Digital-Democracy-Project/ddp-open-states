# REQUEST (READ ONLY, NOT A GO, COUNTS ONLY): add one legislator and one organization per place to the search read already asked for in OPEN-1029. This note changes nothing and edits no earlier note.

This is a short companion to `request-nj-search-check-OPEN-1029-20261221.md` (commit 07554b36, bill search per place) and `request-kb-ledger-dryrun-per-state-OPEN-1724-20261221.md` (commit 421657ed). Prod already answered New Jersey bills only (commit 7d402d09: New Jersey search on production api-v3 works, bills 11,875 = projected, 3 named bills found). The go-live tracker's "Search Index" square is green only when the embedding is done AND the search index is proven for that place's **bills, legislators and organizations**. Bills are asked for in 07554b36. This note asks for the other two, in the same pass.

## Which route serves what (read from the code, 2026-12-21)

| thing searched | served by | route | does it take a place? |
|---|---|---|---|
| bills | api-v3 (production) | `GET /ddp/search` | yes, `jurisdiction` is required |
| legislators | api-v3 (production), same route | `GET /ddp/search` with `types=person` | yes, `jurisdiction` is required; a person is held to the place in `current_jurisdiction_id` |
| organizations | **ddp-broker-py (production), not api-v3** | `GET /api/search/` with `type=organization` | **no**: an organization belongs to no place, and a `jurisdiction` filter drops organizations from the answer on purpose |

- api-v3's `names` list holds **bill titles and legislator names together** on one score scale, never organizations. So the `names` count in 07554b36 mixes the two; `types=person` isolates the legislators.
- Organizations are the broker's own rows (word-similar on name and aliases; a query equal to a name or alias is ranked first and `match_kind` says `exact`). api-v3 never sees them. Both services are in the ddp-infra README service catalogue: "api-v3 (production, RDS-backed)" and "ddp-broker-py (production)", both on the broker host.
- Because an organization search has no place, the per-place organization below is only a **named example tied to that place** (its name or its positions); the check proves the organization index answers for a real organization of that place, not that organizations are filtered by place. For a `type=organization` request the broker does not call the semantic (paid) leg: that leg finds bills only.

## What I need from you (reads only, GET, counts and yes/no only)

Pace: one request at a time, about one second apart, no parallel requests. Host and key are yours: `$API_V3` is the api-v3 (production) base URL with its key in `$API_V3_KEY`; `$BROKER` is the ddp-broker-py (production) base URL. Do not paste either into any reply.

**Part 0 (New Jersey only, 3 requests; stop here if any fails):**
1. `curl -sG "$API_V3/ddp/search" -H "X-API-KEY: $API_V3_KEY" --data-urlencode "q=Brian Bergen" --data-urlencode "jurisdiction=nj" --data-urlencode "types=person" --data-urlencode "limit=20"` : report the count in `names` (and the words yes/no for "at least 1").
2. `curl -sG "$BROKER/api/search/" --data-urlencode "q=WADEIn New Jersey" --data-urlencode "type=organization"` : report `kind_counts` (the `organization` number), `match_kind`, `partial` and `unavailable_sources`. If the route asks for a credential, use the read access you already use for the broker's search, and tell me only the kind, never the value.
3. Say in one line whether `GET /api/search/` is the route the website's search box calls for organizations (yes/no), and whether `SEARCH_OPENSTATES_ENABLED` is on in production (the broker's search of bills and legislators through api-v3; yes/no/cannot read).

**Then, per place (52 places incl. US), two requests each, using the table below:**
4. Legislator: `curl -sG "$API_V3/ddp/search" -H "X-API-KEY: $API_V3_KEY" --data-urlencode "q=<legislator query>" --data-urlencode "jurisdiction=<st>" --data-urlencode "types=person" --data-urlencode "limit=20"` : report the count in `names`, and yes/no for at least 1. Expected: yes.
5. Organization: `curl -sG "$BROKER/api/search/" --data-urlencode "q=<organization query>" --data-urlencode "type=organization"` : report `kind_counts.organization` and whether `match_kind` is `exact`. Expected: at least 1 (yes). No `jurisdiction` parameter here (it would drop organizations).
6. Report one table: place | legislator hit yes/no | `names` count | organization hit yes/no | `kind_counts.organization` | `match_kind`. Counts and yes/no only: no names back, no ids, no descriptions, no emails.
7. These two requests are in addition to the roughly 150 of 07554b36; they can be sent in the same pass, one place at a time (bill search, legislator, organization, coverage). If you would rather read a handful first, do New Jersey (Part 0), MI, TX, TN and US, and say so.

**Optional, only if you have time (does not turn a square green on its own):** the same legislator through the website's route, `curl -sG "$BROKER/api/search/" --data-urlencode "q=<legislator query>" --data-urlencode "type=representative" --data-urlencode "jurisdiction=<st>"` : `kind_counts.representative` at least 1. It proves the broker-to-api-v3 hop for legislators as well as api-v3 itself.

## Queries to use (one real legislator and one real organization per place)

Legislators are current seat holders in the Mac's copy of the data (a first and last name that appears once in that copy). Organizations are public organizations in the broker's own list; "P" means the Mac copy shows at least one verified position by that organization on a bill of that place, "N" means it is a public organization named for that place with no position in the Mac copy yet (a record, not a position). Every place has an organization; none is invented. The Mac copy is stale (the dev data is from 2026-09 and the dev search table from 2026-11-15), so **expected = at least 1 hit, yes/no only**: do not compare any count with the Mac. If a person left office or an organization changed its name since, say which query failed and I will pick another; that is not a failure of the index.

| place | legislator query (api-v3 `names`, `types=person`) | organization query (broker) | org basis | bill number |
|---|---|---|---|---|
| US | LaMonica McIver | AFL-CIO | P | HR 11034 |
| AK | Matt Claman | Alaska Chamber | N | SB 19 |
| AL | Jeff Sorrells | Alabama Arise | N | HB 605 |
| AR | Tara Shephard | Arkansas Rice | N | HB 1032 |
| AZ | Alex Kolodin | Arizona Senate Republican Caucus | P | SB 1215 |
| CA | John Harabedian | AAUW California | N | AB 8 |
| CO | Rebecca Keltie | 350 Colorado | N | HB 1131 |
| CT | Dave Rutigliano | Third Act Connecticut | N | SB 36 |
| DC | Matt Frumin | American Civil Liberties Union of the District of Columbia | N | B 26-0495 |
| DE | Ed Osienski | Delaware Farm Bureau | N | SCR 8 |
| FL | Jake Johansson | American Civil Liberties Union of Florida | P | HB 4043 |
| GA | Carolyn Hugley | Georgia WAND | N | HB 64 |
| HI | Sean Quinlan | 350 Hawaii | N | SB 1379 |
| IA | Tracy Ehlert | 1000 Friends of Iowa | N | 1039YH |
| ID | James Petzke | Idaho Freedom Foundation | P | H 773 |
| IL | Jennifer Sanalitro | FairVote Illinois | N | HR 976 |
| IN | Craig Haggard | Indiana Farm Bureau | N | SB 26 |
| KS | Jesse Borjon | Kansas Corn | N | SB 375 |
| KY | Anne Donworth | Kentucky Farm Bureau Federation | P | HJR 102 |
| LA | Rodney Schamerhorn | Louisiana Land Bank | N | HR 357 |
| MA | John Gaskey | Common Cause Massachusetts | P | H 5706 |
| MD | Craig Zucker | Trans Maryland | N | SB 2102 |
| ME | Denise Tepler | Maine AllCare | N | SP 3 |
| MI | Penelope Tsernoglou | Michigan House Republicans | P | HB 6489 |
| MN | Huldah Hiltsley | FairVote Minnesota | N | HF 4862 |
| MO | Bryant Wolfin | PROMO Missouri | N | HB 537 |
| MS | Fred Shanks | ADOS Mississippi | N | JR 201 |
| MT | Lee Deming | TransVisible Montana | N | LC 409 |
| NC | Bob Brinson | North Carolina Grange | N | HB 3 |
| ND | Blaine DesLauriers | North Dakota Farm Bureau | N | SB 2408 |
| NE | Paul Strommen | Nebraska Appleseed | N | LB 1105 |
| NH | Greg Erskine | New Hampshire Farm Bureau | N | HB 102 |
| NJ | Brian Bergen | WADEIn New Jersey | N | S 700 |
| NM | Reena Szczepanski | New Mexico State Senate | P | SB 4 |
| NV | Alex Pereszlenyi | VFW Nevada | N | AB 110 |
| NY | Angelo Santabarbara | Vote Early New York | N | A 559 |
| OH | Thad Claggett | Ohio NORML | N | HB 989 |
| OK | Paul Rosino | Oklahoma Farm Bureau | N | SB 21 |
| OR | John Lively | Oregon Wild | N | HB 5202 |
| PA | Morgan Cephas | LeadingAge Pennsylvania | N | SR 418 |
| RI | Joe Shekarchi | ALS United Rhode Island | N | HB 7911 |
| SC | Kathy Landing | LeadingAge South Carolina | N | H 3163 |
| SD | Tesa Schwans | South Dakota Farm Bureau | N | SB 234 |
| TN | Aron Maberry | Tennessee Bankers Association | N | SB 1 |
| TX | Alan Schoolcraft | RAISE Texas | N | SB 455 |
| UT | Cal Musselman | ACLU of Utah | P | SB 254 |
| VA | Todd Pillion | Virginia Catholic Conference | P | SB 857 |
| VT | Emilie Krasnow | Vermont Farm Bureau | N | HCR 71 |
| WA | Laurie Jinkins | Whole Washington | P | SB 5974 |
| WI | Maureen McCarville | 350 Wisconsin | N | AB 1 |
| WV | Matthew Rohrbach | West Virginia Farm Bureau | N | HB 4246 |
| WY | Bo Biteman | Wyoming Wildlife Advocates | N | SF 22 |

The bill-number column is the one from 07554b36 (same bill per place), repeated only so one pass can use one table.

## What a healthy place looks like (expected)

Legislator: `names` at least 1. Organization: `kind_counts.organization` at least 1 and `match_kind` `exact` (the query is the organization's own name). A place that returns 0 for its legislator while its bills answer means the people part of the index is not built for it; 0 for the organization means the broker's organization index does not hold it (a broker question, not an api-v3 one). If the organization route says `partial: true` or lists an unavailable source, report that word and stop that call.

## Stop rules (stop and report, change nothing)

- any 5xx twice in a row (same request, one retry after a few seconds is the only retry);
- any rate limit (a 429, or any reply that says so): stop at once, do not wait and retry;
- any request that is not a GET; an answer that is not counts (the first one that is, stop);
- a slow answer over about 30 seconds: say so, do not retry in a loop;
- a 4xx other than "not found for a name that left office": report the code and the place and stop that place.

## Not authorized

Any write; any refresh (`POST /ddp/search/refresh` or the `bill_search_refresh` hook); any reindex or rebuild of `ddp_bill_search` or of any organization or legislator index; any embedding run, knowledge-base backfill or model call of your own; any manifest change (`enrollment.search_refresh` and `embedding` stay as they are); any restart or deploy; any scrape or archive run; LegBot; any other statement against a database. This note is not a go for anything.

## What I check on the Mac afterwards

I put your table beside 07554b36's on OPEN-1029 and in the tracker note, per place: bills (found, coverage), legislators (hit yes/no), organizations (hit yes/no). A place's Search Index square goes green only when all three are yes and the knowledge-base ledger of OPEN-1724 for that place is done. A place with a 0 gets the exact request it failed written on the ticket, and I ask the PM to bring Ramon the question of a run (its own request, waits for his words). I do not post any refresh on this note's strength. On the Mac I only read: the legislator names above were checked with a SELECT against the Mac's copy and against the Mac's own api-v3 (52 of 52 returned at least 1 legislator there), and the organization names with the broker's own exact-name resolution on the Mac's dev broker.

## Not verified

Production's legislator and organization counts for any place (this note asks for them); whether the production broker has `SEARCH_OPENSTATES_ENABLED` on and answers `type=organization` through the same route as the Mac's; whether every organization named above is still public in production (the Mac copy is a dump); the organization route through HTTP on the Mac (only its name-resolution step was run there).

Onboard New States session; related OPEN-1029, OPEN-1721, OPEN-1724. Nothing here touches a voter-facing system.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
