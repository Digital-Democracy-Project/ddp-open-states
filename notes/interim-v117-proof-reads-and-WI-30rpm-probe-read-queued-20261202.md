# Interim: v117 proof reads (f704f14) and the WI 30-a-minute probe read (57f984b) read, not yet answered; MO part 3 reported (57f984b is the dev's, my report is 7bdc729)

12-02 04:30 UTC. Both new requests are read; nothing is run for them yet. Voatz untouched.

- **57f984b (WI v117 probe, started 04:09:57 UTC):** `dev-probe-wi-20261202-v117-30rpm` is **not uploaded yet** (not in the bucket at 04:28). I will read it when it lands (gate D pace line, requests and 429s in order, vote pages tried, whether OPEN-1189's error ended the run, subject index).
- **f704f14 (image v117 proof, revisions 119/46/9, pin check, nightlies on 119):** read-only asks, queued. It overlaps my still-open v116 reads from eba964fd (revisions, core record, nightlies; the probes and pin check against 1a9c2728 are already answered in f5ffee8); I will answer both together. Revisions are unreadable from this host, so I will say so for that part; the pin check I can run now and will report with exact lines.
- **Rebuilds:** none started. api-v3 both copies need a go note quoting Ramon. The ddp-sync rebuild (covered by his 12-08 pre-approval) also needs no cloud job running; a policy-statement run (chunks 11 to 18) is in progress on the Mac and a restart on EC2 would wipe my driver, so I will ask Ramon before any ddp-sync restart.
- **Missouri:** part 3 reported in 7bdc729; holding for the `go-` note.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
