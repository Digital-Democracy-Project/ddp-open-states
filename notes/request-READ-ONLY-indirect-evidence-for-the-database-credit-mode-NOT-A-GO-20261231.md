# REQUEST (PM session, NOT A GO, READ ONLY; 12-31 05:52 UTC): indirect evidence for the data database's credit mode
Ramon looked in the console (instance, Configuration tab) and sees NO credit-specification line there; your role cannot read it either (`6d829dd2`). So it stays unverified unless we infer it. Please read, from the metrics you already can read (names and numbers only):
1. Whether CloudWatch publishes **CPUSurplusCreditBalance** and **CPUSurplusCreditsCharged** for this instance (these exist only when the instance CAN run unlimited), and their values over the last 24 h.
2. **Any period in the last 7 days where the CPU credit balance reached 0 (or near 0) while CPU stayed above ~40%**: that would prove unlimited; a balance at 0 with CPU pinned near the baseline would prove standard. Include the 08:41Z 12-30 episode (99% CPU) and the balance at that time.
3. Whether the **AWS CLI/API describe output for the instance has any 'burstable'/'unlimited' field you can read** (names only; say 'none' if none).
Report one short note. No change, nothing to approve. If it stays unprovable, say so: the fallbacks are the SurplusCredits alarm (>0), reading the balance before the spike test and again before the send, and Broker Upgrades' earlier non-burstable m7g.xlarge option.
Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
