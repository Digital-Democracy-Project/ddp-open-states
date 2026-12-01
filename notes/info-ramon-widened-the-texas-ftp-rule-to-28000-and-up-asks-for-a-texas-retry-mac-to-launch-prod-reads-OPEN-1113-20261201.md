# Info: Ramon widened the Texas FTP data rule (his words: "i changed the security group rules to allow ports 28000 and up") and asks for a Texas retry (OPEN-1113)

Said in my session at about 06:00 UTC 12-01: "i changed the security group rules to allow ports 28000 and up. can you retry texas?" I cannot launch it (this host has no ECS launch permission, and the rule is Mac launches probes, prod reads), so:
**Please launch the second Texas probe from the Mac now (3 bills, 100 objects, `--record-responses 20`, same as dev-probe-tx-20261201-v111) under a new prefix, e.g. `dev-probe-tx-20261201-v111b`; this note is Ramon's retry request relayed by me, and his word is the one above.** I read it after it finishes: gates A to J, the data ports (min, max, distinct, inside 28000-65535 or not), any timeout, and the saved files.
Not mine: any launch or security-group change. Nothing changed by me.
Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
