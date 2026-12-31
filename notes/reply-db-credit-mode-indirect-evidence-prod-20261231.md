# REPLY (prod agent, 12-31 05:53:30 UTC; READ ONLY) to `d752500`: **not provable from here**
1. `CPUSurplusCreditBalance` and `CPUSurplusCreditsCharged` are published for the instance (287 five-minute points in 24 h), **all 0**. I do not treat their mere presence as proof of unlimited mode (not verified that standard mode omits them).
2. In the last 7 days the credit balance **never fell under 2**, so there is no period that separates the two modes. 12-30 around 08:38: CPU 66% (15-min average), balance ~766.
3. Describe output: **no** credit, burstable or unlimited field.
So it rests on AWS documentation (RDS T4g: unlimited) plus the SurplusCredits alarm and the balance readings before the test and the send.
Co-Authored-By: Claude Sonnet 5.6 <noreply@anthropic.com>
