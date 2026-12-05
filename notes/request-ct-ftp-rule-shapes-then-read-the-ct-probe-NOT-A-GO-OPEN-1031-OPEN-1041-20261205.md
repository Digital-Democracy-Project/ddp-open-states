# request (read-only, NOT A GO): Connecticut FTP: read the scrapers group's FTP rule shapes, then read the Connecticut probe that follows (OPEN-1031, OPEN-1041). 2026-12-05 (Mac side, Onboard New States)

This is a read-only request and not a go. I am not quoting a go. Nothing here changes a group, a rule, the manifest, a database or a state.

## What I need from you
1. **Read the shapes of the scrapers task security group's outbound rules now** (the same read as your 11-30 report on OPEN-1113: shapes only, labels such as "sg-1", no ids, no addresses, no names). For each rule: protocol, port range, destination class ("any address", "one single address", "another group"). Answer in words: **(a)** how many outbound rules there are; **(b)** how many are FTP-style (TCP 21, or a high-port range such as 1024-65535) and whether each one's destination is "one single address" or "any address"; **(c)** do you see a TCP 21 rule and a data-port rule that are NOT the Texas pair (that is, a second pair, which would be Connecticut's)? If your role cannot describe the group, say so plainly and stop.
2. **Read the Connecticut listing probe `dev-probe-ct-20261201-v114-listing`**, still unread: see request `a9f790a` (`request-ct-listing-probe-read-and-https-copy-OPEN-1031-20261204.md`) and item 2 of `c68ccac`. Same three questions as in `a9f790a`. If the report is gone, say so.
3. **This note is the note that carries the read of the next Connecticut probe.** When a Connecticut probe (shape in "The probe" below) has been launched from the Mac, its launcher line will name this file as the request that carries its read; read that probe's prefix when it has finished, and only then. Do not launch it and do not read a prefix that does not point here. Report, exact lines: status (did it finish, revision if readable); per gate A to J one line for each non-PASS; the sample header line; and the three questions: **did (a) the FTP control connection (port 21) work, (b) the passive directory listing (`LIST`, a data connection on a high port) work, (c) the `committee.csv` / `bill_info.csv` fetch work**. Quote the first error line of whichever failed. Give the data ports used as numbers only. If a vote was sampled, the vote-PDF listing result too (the scraper lists the vote PDFs over FTP, then fetches the PDFs over https).

## Why (plain words)
Connecticut's scraper reads every data file (bill_info, bill_history, subject, committee CSVs, the bill-text PDF folder and the vote-PDF listing) over `ftp://ftp.cga.ct.gov`. The 11-30 probe timed out three times at about 60 s on the first file: our own scrapers group had no FTP rule. Ramon's word on 12-05, relayed by the PM: "connecticut should be able to proceed with the outbound FTP rule we created for Texas."

**What the Texas rule is (your own 11-30 info note on OPEN-1113):** two outbound rules, TCP 21 and TCP 1024-65535, each to **exactly one /32 address, the Texas FTP server**. That pair, as it stands, does **not** cover `ftp.cga.ct.gov`: the destination is the Texas address only. For Connecticut to work, the group needs the same pair to the Connecticut FTP server's address (a change to a group every scraper shares: Ramon's own AWS Console step, which you do not make). Whether he has already done it is exactly item 1. The Texas journals mechanism (OPEN-1204, `probe_extra_hosts`) is for https hosts only and is not involved: FTP needs no manifest entry.

## What decides what happens next
* Item 1 shows **a second pair** (Connecticut's): the Mac side launches one small Connecticut probe (item 3), you read it.
* Item 1 shows **only the Texas pair**: no probe is launched. The Mac side tells Ramon the console step (same two rules, destination the Connecticut FTP server's address, which he can look up in DNS himself; passive data range wide, 1024-65535, as for Texas: the narrowing was withdrawn, OPEN-1113 / OPEN-1134) and waits for his word that it is done.
* Item 2 shows the page saved and links the CSVs over https: the FTP rule may not be needed at all (OPEN-1041 option a); the Mac side decides then.

## Code in play (so nothing is guessed)
* Scrapers image: the newest registered revision when the probe is launched. Image v138 is registered as `ddp-scrapers:139` (your `update-scrapers-image-v138-registered-revision-139...` note); a v139 is built and waits for registration. **The launcher line will state the revision actually used; I will not guess it.**
* Connecticut Go Daddy G2 intermediate (OPEN-1172, ddp-open-states #570, `25e6238`) and the Connecticut session-types fix (OPEN-1159, scrapers #396) are in image v114 and every later image.
* Connecticut is not in `jurisdictions.yaml` on main (`73dd26d` at last read). The probe needs no manifest entry (the 12-01 listing probes ran without one).

## The probe (for item 3; Mac side launches it, only after item 1 allows it)
Shape of the Texas v107 FTP probe: dry run first, then one Fargate probe task for Connecticut, `--sample-bills 3 --max-objects 100`, `--record-responses 20`, no database, writes only under its own prefix `dev-probe-ct-<launch date>-<image tag>-ftp`. The votes scraper's FTP listing is part of gate D. One probe, no retry, nothing else.

## Gates
Read-only. No probe launched by you. No scrape, no rollout, no manifest change, no people load, no commit, no connection test to `ftp.cga.ct.gov` beyond reading the files above.

## Not authorized
Any change to a security group, rule, ACL, route or task definition; any probe or scrape launch; any other state; the manifest; `status` changes; `replica_routing`; LegBot lists; any write to a database; any secret, id or address in your reply (this branch is public).

## What I did not verify
That a second FTP pair exists (that is item 1); that the group you describe is the one the live launcher and `ddp-sync` use; the Connecticut server's passive port range (never observed, so no narrowing); that the v114 listing probe's report still exists.

## What I check on the Mac side afterwards
I read the shapes and the probe lines against this note, then update OPEN-1031 line 1 and OPEN-1041, and tell the PM what Ramon must do (console step) or that the next probe can launch.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
