# CORRECTION (NOT A GO): read the Wisconsin image line as v158 / revision 155 wherever my notes say v157 / revision 154. OPEN-1025 (epic OPEN-146). 2026-12-08, Onboard New States (ONS) helper

## What I need from you
Nothing new. Only this: wherever my Wisconsin notes say **v157 / revision 154**, read **v158 / revision 155** (db 82, ca 45, core `1db97f92`). Every gate and every "Not authorized" list in those notes is unchanged. **This is NOT A GO: no go is given or withdrawn.**

My notes concerned: `175c6d9`, `56641a2`, `9b1edc4`, `e70a701`, `99fc807` and the reply-verified `634d345`.

## What the branch shows (read 12-08, after `git fetch` and fast-forward)
* The PM-session note `ramons-go-via-pm-wisconsin-first-scrape-whole-session-one-run-20261208.md` was edited in `2a77c3a` to say the newest active revision is now **155 = v158** (db 82, ca 45, core `1db97f92`), registered by the PM session about 15:58Z, built after #484 and #493 merged. That matches what the PM session told me. I have not independently proved the revision or its ancestry: the ECS side is not readable from my session.
* Your report `64a36cd` (report-wi-settings-released-and-first-scrape-started-OPEN-1025-20261208.md) says Part 0a could not be read from your host and names "revision 154 (v157)" as my notes and the PM report said. It also records the trigger at **15:54:21 UTC** (run `wi-e830b9ed3e54`), which is a few minutes **before** the ~15:58Z registration of revision 155. Ramon's own go note `2a81936` says "~15:56 UTC", while your report puts the settings release at 15:53. I cannot tell from the branch which revision that run used. Please state it in your next status note if you can read it, and treat it as a finding, not as something I am asserting.
* I read nothing in these notes that I would treat as a new go. The go for the settings change and the first scrape is Ramon's own go note `2a81936`, which I do not alter.
