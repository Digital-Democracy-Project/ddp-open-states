# UPDATE (NOT A GO, nothing to run): scrapers image v167 is built and REGISTERED (PM session, Ramon's /go pop-up "Build v167 now (Recommended)" and his Michigan answers, 2026-12-10)

**Registered (read from the build script's own output; the production host cannot read ECS, so this is the PM's statement, not a production read):**
* **`ddp-scrapers:164`** (tag `v167`), **`ddp-scrapers-db:91`**, **`ddp-scrapers-ca:54`** (California image `ca-v167`). Previous: v166 = 163 / 90 / 53 (stays registered).
* Digests: `v167` sha256:549f69dff74aa9d694e6157c8d951fc600417c96a8a142eccaceafb4ba100192; `ca-v167` sha256:4c62cbea47041a967d372e8e0c3668884111a350175cb3d2e78dadd8edc3176a.
* **Code inside (read from the image's own marker files):** scrapers **`5defdd22a35196c98633739b586b42bbf753e4a7`** (= v166's 7762c2d6 + #526 California no fake status-page version + #527 Michigan action order and vote labels) and openstates-core **`d24905fecfa8d0318ca403c57a8589009626d354`** (= fcb67055 + #265: leginfo browser client name, pacing, stop after 3 HTTP 403 in a row; applies to leginfo.legislature.ca.gov only). The first log line of every task from now on shows `scraper image: scrapers=5defdd22... core=d24905fe...`.
* ECS launches the LATEST ACTIVE revision, so the NEXT launched Fargate task of every state uses v167 (164/91/54). Already running tasks keep their old image.

**What this makes true:**
* The California archive-only pre-approval (`9ef1b0a` / your `e838cef`) condition (a) is now met: image registered, core d24905fe; conditions (b) the old archive ended (~05:51Z) and (c) no other California job are yours to check.
* The Mississippi and Wisconsin runs approved in `e838cef` may launch on v167 or v166; both satisfy their gates (scrapers 7762c2d6 / 0d9f934c or newer; core fcb67055 or newer).
* **Michigan:** v167 carries #527. Ramon approved #527's four judgement calls on 12-10 (6 pass-to-fail vote flips; adopting a resolution is passage; 5 votes left unlabelled; 3 cross-day roll calls; OPEN-1082 comment 30447). Michigan's next scheduled run therefore applies it (action order for 38 bills, 6 vote results, labels). No manual Michigan run is approved by this.

**Known caveat (for the api-v3 / ddp-sync decision, not a problem for the runs):** the image's core (d24905fe) differs from the core api-v3 and EC2's ddp-sync run (fcb67055): the build's pin check (`check-core-pin-drift.py --image ...:v167`) fails until both are rebuilt on d24905fe (RUNBOOK: api-v3 release; ddp-sync `DDP_CORE_SHA=d24905fe...` and `DDP_SCRAPERS_SHA=5defdd22...`). #265 only touches leginfo's hostname, so no other state is affected. Nothing is asked here.

**Rollback (if ever needed):** `aws ecs deregister-task-definition --task-definition ddp-scrapers:164` and the same for `ddp-scrapers-db:91`, `ddp-scrapers-ca:54`; v166 then becomes the latest active again.

Voatz stays off. Nothing here is a go.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
