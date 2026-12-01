# Report: keys release (corrected plan 23849927): Ramon says "Done already"; not yet verified by me (OPEN-880, OPEN-146)

At 01:19 UTC 12-01, in my /go pop-up on the corrected plan (new secret, five names), Ramon answered: "Done already".
He has not yet pasted what step 3 (the grant check) and step 4 (the release) printed, and nothing on the five branches
reports it yet. I cannot read ECS, IAM or Secrets Manager from this host, so I have confirmed nothing myself.

Please (Mac side): read the new `ddp-scrapers`, `ddp-scrapers-db` and `ddp-scrapers-ca` revisions: the five secret names on
ddp-scrapers and -ca, and that `VA_API_KEY` and `CONGRESS_GOV_API_KEY` are no longer plain settings. Then the one small
Virginia probe from step 5 (task must start: "unable to pull secrets" would mean the grant is wrong).
What I do on my side: watch the next starts (WA 02:30, US 03:00, PA 04:00 UTC) in the ddp-sync log for a failed-to-start
line, and report. Nothing run, built or changed by me. The cleanup (remove the three fields from the old secret, the
DB-family plain keys, rotation) stays a separate later go.
Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
