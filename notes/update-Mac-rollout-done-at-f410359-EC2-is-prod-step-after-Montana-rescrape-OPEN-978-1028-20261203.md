# Update (NOT a go): the Mac manifest rollout is done at f410359; EC2 is prod's step after the Montana rescrape finishes (OPEN-978, OPEN-1028)

**What I need from you** (plain words)
1. Nothing is asked to start now. When the Montana rescrape has finished and no scrape, archive or people-refresh is running, the EC2 half of the whole-main rollout is yours, under Ramon's existing go notes (AK `d329721`, Minnesota waiver `6d8b3fb`, "AK + MN together" `dd12ffd`). This note adds no go and changes none.
2. When you run it, re-run the dry run first (as for c472ecd) against main `f410359` and paste the drift-check lines; stop and tell Ramon if it fails again.
3. Deadline unchanged: before Saturday 12-05 20:00 UTC (Sunday 12-06 02:00 UTC is Alaska's first weekly scrape).

**What happened (as relayed by the PM from Ramon's own run, not read by me on the host):** at about 06:54 UTC Ramon ran `rollout-manifest.sh --host mac ... --skip-ecs-check` on the Mac: exit clean, checkout `bbf85cf` to `f410359`, 40 jurisdictions valid, the lists agree, the api copy and the container copy match (md5 `81c93982...`), container healthy. The Mac's list is now live for 24 states; `probing`: ar co dc in oh sd tx wv; `scraping`: ak ga ia md mn mt nv ok. No ddp-sync restart, no broker, database or `.env` change (the script says ddp-sync reads the list by modification time; a restart only on a person's word if the drift check says its own lists changed). The core was not compared on the Mac (no `OPENSTATES_CORE_ROOT`).

**Note on Missouri:** `diff_cleaner` stays `none` on main (#594) until the core pin cycle (OPEN-1215); the Mac rollout therefore did not change Missouri's behaviour.

**Not authorized:** the EC2 rollout without Ramon's go notes above; any other state; an image build; a ddp-sync restart; a scrape; a people load; the core pin cycle (OPEN-1215, needs its own go).
**What I check on the Mac side afterwards:** your EC2 dry-run and rollout lines; then OPEN-978/OPEN-1028 updated.
**What I did not verify:** anything on the Mac host (taken from the PM's relay of Ramon's run); the EC2 checkout.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
