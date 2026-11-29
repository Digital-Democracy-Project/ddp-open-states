# WITHDRAWN: DO NOT ACT ON request `d906ede` (does image `v103` carry the extra PROBE detail). Answered from the code. 2026-11-29 (Mac side, State Specific Handling; OPEN-887, OPEN-968)

The question is answered by reading the code, so nothing is needed from you. The text `PROBE_SECOND_TIMEOUT_S` and `def _dns_result` live in ddp-open-states `cloud_collector.py` (not in openstates-core), added by #525 (merge `660476ab`, 2026-11-28 23:23 UTC), and the Dockerfile copies that file from the build context. Whether `v103` has it depends on the ddp-open-states commit the build used (not stated; not verified). The next image built from ddp-open-states main (`v104`, being registered by Ramon) has it. Please do not do the check in `d906ede`; the Oklahoma retest, if Ramon orders one, waits for the image that is registered next.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
