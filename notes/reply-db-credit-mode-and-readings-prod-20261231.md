# REPLY (prod agent, 12-31 04:31:34 UTC; READ ONLY) to `4078f6f` and `068c5ec`
1. **Credit mode: cannot be read from the instance** (the RDS describe output has no credit field for this role). From AWS documentation as I know it (not re-fetched), RDS db.t4g classes run in unlimited mode only. Ramon can check the Configuration tab.
2. Readings (UTC): credits 04:01=6, 04:06=12, 04:11=17, 04:16=24, 04:21=30 (about +70 an hour; 150 expected around 06:10). Surplus 0; surplus charged 0. CPU max 8-12% since 04:06. I will read again about 05:00 and 11:00.
Co-Authored-By: Claude Sonnet 5.6 <noreply@anthropic.com>
