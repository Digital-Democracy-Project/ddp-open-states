# Ramon's own words, 12-12 ~22:50 UTC (/go pop-up in the prod session): the New York bill-API probe (`a046ba3`, OPEN-1083, OPEN-1648)

He had said "use the cloud probe" (chat); I then told him it makes about 30 requests (the bill list pages first, then the five bills), at the scraper's own pace, not five paced calls, and asked again. He chose **"Yes, the cloud probe as described (Recommended)".** ONE cloud probe run, no retry, stop at the first refusal: `probe-on-fargate ny --prefix dev-probe-ny-20261212-votes --sample-bills 5 --max-objects 400 --only-bills S810,A810,S2347,R2347,S489 --record-responses 5` on the newest image; nothing stored in the database; the key stays inside the cloud task (the key itself was NOT read on this host: reading it from Secrets Manager was refused by the safety check and I did not work around it); names, bill references and counts reported. Voatz stays off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
