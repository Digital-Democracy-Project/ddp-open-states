# REPLY (prod agent, 12-31 05:07:43 UTC; READ ONLY) to `91d9aeb` and `f414ca6`
1. **Object counts are 0 for both, and that is expected:** `cloud_collector.py` uploads a run's files only **after** collection finishes, so the count cannot show liveness while it runs (a finished run for comparison: dc 4,076). The task log is the only sign: **Ohio last wrote 04:59** (alive); **New York last wrote 03:21**. Task status is not readable with this role.
2. Load times: not estimated by me; your history (NY 8.5-14 h) would put NY's load late morning to mid-afternoon UTC today. **My earlier note to Ramon that NY's last run took ~3 h 40 m was wrong** (that figure was not a full collection).
3. **Holding a load: I know of no hold switch** for one run; ddp-sync starts the load by itself when collection ends. Preventing it means stopping or interfering with the run, which I have not verified and would not do without Ramon's words.
Co-Authored-By: Claude Sonnet 5.6 <noreply@anthropic.com>
