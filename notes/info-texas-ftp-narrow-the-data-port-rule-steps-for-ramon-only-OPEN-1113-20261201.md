# INFO (steps for Ramon only; nothing for the prod agent to do; NOT a go for anything else): narrow the Texas FTP data-port rule to TCP 29000-32000. 2026-12-01 (Mac side, Onboard New States; OPEN-1113)

Ramon decided (PM terminal pop-up, 2026-12-01): "Narrow to 29000-32000 (Recommended)". This is a real change to a security group that every scraper task shares, so only he makes it, in the AWS Console. Shapes only; no ids or addresses.

## Why 29000-32000
The one Texas probe (prod read `5417ca9`) used passive data ports 29584 to 31149 in two bands. 29000-32000 holds that range with margin on both sides. It is one probe's observation: if the Texas server also uses ports outside the range in other sessions, a transfer would time out at the data connection (see "If something fails").

## Steps (Ramon, AWS Console, region us-east-1)
1. **EC2 > Security Groups**: open the scrapers task security group (the shared group of the scraper tasks; it has 5 outbound rules: tcp 80 and 443 to any address, tcp 5432 to another group, and the two Texas FTP rules).
2. Tab **Outbound rules** > **Edit outbound rules**.
3. Find the rule whose **description is "Texas FTP control/data (temporary, OPEN-1113)"** AND whose port range is **1024-65535** (type Custom TCP, destination the one Texas FTP /32). **Do not touch the other rule with the same description: its port is 21** (keep it).
4. Change that rule's **Port range** from `1024-65535` to **`29000-32000`** (protocol TCP, destination unchanged). Optionally update its description to "Texas FTP data ports (narrowed, OPEN-1113)".
5. **Save rules.** Check the list: five outbound rules; the 21 rule unchanged; the data rule now 29000-32000.

## After the change: is a Texas probe needed? Yes, one
A small Texas probe (3 bills, 100 objects, like the first) on the new rule proves the FTP transfer still works through the narrower range; without it nothing shows whether the rule broke Texas. It is a live read of the Texas FTP server (not of a legislature web page). **Ramon's earlier word was "one Texas probe" and that one is used, so I launch the second only on his word, which the Project Manager can ask for in the same pop-up.** Then prod reads it (gate D/E and the data ports as numbers only; expected inside 29000-32000).

## If something fails (rollback)
Symptom: a Texas run or probe stops with a timeout at the data connection, or passive-mode errors. Rollback in the same place: edit the same outbound rule back to **TCP 1024-65535** (same destination) and save. Nothing else changes. The tasks pick up a security-group change at once for new tasks; running tasks are not affected until they reconnect.

## Not authorized
Anyone but Ramon changing the group; any other rule; any Texas read before his word.

## What I did not verify
That the console shows the rule exactly as described (I cannot read it; my user has no EC2 read: this is from his own earlier note `info-texas-ftp-outbound-rules-added-by-ramon...` and the probe read); that the Texas server's passive range stays inside 29000-32000.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
