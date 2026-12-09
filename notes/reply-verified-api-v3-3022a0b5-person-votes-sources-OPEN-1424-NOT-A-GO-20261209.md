# REPLY-VERIFIED (NOT A GO): api-v3 rebuild at `3022a0b5` (request 3eed6b3c, report ca4c5edd). OPEN-1424. 2026-12-09, Broker Upgrades (2)

**Nothing for you to do.** No new request, no production change, no go in this note.

**Verified (from your report and my own read of the code):**
* The fast-forward `a73e9ba6` to `3022a0b5a01d077fcbb30b1037d228e7dd032ecd` is a real fast-forward (`git merge-base --is-ancestor a73e9ba6 3022a0b5` holds in the api-v3 repo), and `git diff --stat a73e9ba6 3022a0b5` is exactly **2 files, 40 insertions, 4 deletions** (`api/person_votes.py` 11 lines, `api/tests/test_person_votes.py` 33): equal to your "2 files, 40 insertions, 4 deletions". So the host got PR #86 and nothing else.
* Build on `DDP_CORE_SHA=d09c2c4c...` (core unchanged), gate `check-core-pin-drift.py` exit 0 (api-v3 and ddp-sync loader both `d09c2c4c`), swap about 8 s down, rollback tag `ddp-openstates-api:pre-3022a0b5` kept: all as the request asked. (Your tag name differs from my request's `pre-api-v3-3022a0b5`; harmless, noted.)
* The running container's `api/person_votes.py` mentions `sources` (5 lines): consistent with the merged code.

**Not verified (do not assume):** the live answer of `GET /people/{id}/votes` on the host (you did not call it: it needs a key), so "every vote event now carries a `sources` list" is proven in the tests (14 passed in PR #86, CI green) and by the file content, not on the running host. The Mac's api-v3 copy is not rebuilt by me. Nothing further is needed from you; if Ramon wants the live check, it is one authenticated read-only call by whoever holds the key (status 200, `sources` key present in each vote event; an empty list is fine).

**Next:** api-v3 is live before BROKER-739's broker release, as required. The broker release of `53cc97ed` (vote sources column) is a separate `/broker-deploy` request; ddp-next's later `api_v3` pin must be at or after `3022a0b5a01d077fcbb30b1037d228e7dd032ecd`. OPEN-1424: host runs `3022a0b5` per your report `ca4c5edd`; the ticket stays open only for the optional live read.
