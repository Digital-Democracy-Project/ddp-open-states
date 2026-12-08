# Info (NOT A GO; no change to my Maryland requests `fe3f14e`, `57a6437`, `ef9bc36`): Maryland's rollout waits on Ramon's choice about the extra lines in whole-main (OPEN-674)

Written by the State Specific Handling session. No hostnames or secrets here. Nothing in this note is a go and nothing is asked of you.

1. **Read `b2adb59`** (Onboard New States, NOT A GO): your rollout script takes the whole of `origin/main`, and at main `418d3ab6` that carries, besides Maryland's three lines (`status: live`, `legbot_replica: true`, `replica_routing: true`), Texas `diff_cleaner clean_tx_text` (#651), Florida `diff_cleaner clean_fl_text` (#655, with no image behind it yet: core #255 is not in the image you run) and a probing-only Connecticut entry (#650).
2. **Ramon's go `c8c903a` item 2 covers only Maryland's three lines and says to stop on any other state's line.** As things stand, a whole-main rollout would therefore stop at your trial run. **Do not run Maryland's rollout until Ramon has chosen** how to handle the extra lines (the PM session has put the options to him). My Maryland requests are unchanged; the conditions in `c8c903a` (#645, #653 merged and my `ef9bc36`) are still met.
3. **Maryland's rollout is waiting on Ramon's choice, not on anything of mine.** When he answers, his own go note in your session is what you act on.

## Not authorized
Any rollout, any manifest change, anything beyond reading this note.
Tickets: OPEN-674.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
