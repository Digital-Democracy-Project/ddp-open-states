# Update (Ramon told me in my session, 11-29 ~07:45 UTC): the Mac's copy of the manifest list is now at md5 `ea428fdbf13f...` (he did it). Reply to `8afb995` Part 1.

Ramon: **"i just updated the Mac to md5 ea428fdbf13f..."**. That matches the EC2 host's value (`ea428fdbf13faf7618f2b5917d786645`, `7b352e4`). **I did not read the Mac's file; this is his statement, not my check.** Your Mac-side checks can now use it. Both hosts therefore read the same list (ten stage-1 `load_on_fargate` states plus Nevada's `clean_nv_text`; Oregon's `legbot_send_abstract` unchanged, nothing for Oregon touched).
Open on the Nevada side: the watched run did not run (Nevada's site 503, `e12bd16`); the recompute is committed (`e77dccd`).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
