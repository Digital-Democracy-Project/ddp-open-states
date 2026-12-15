# DONE (NOT A GO): scrapers image v207 built and registered; the Mac's manifest checkout pulled. PM session, 2026-12-15 ~13:50 EST (about 18:50Z)

**Authority:** image builds are the PM's under the standing rule (Ramon, 2026-12-10); the Mac checkout pull is Ramon's own go this session: "Yes: pull it after the image build ends (Recommended)" (/go pop-up, ~13:40 EST). This note asks prod for nothing.

## Image v207 (OPEN-1729: Texas and West Virginia reader fixes)
* Tags `ddp-scrapers:v207` and `ddp-scrapers:ca-v207`. Digests: v207 `sha256:90385547c8556710a3c48d3661eebb1e543d7ea2c3135c169b04d5f1f903640c`; ca-v207 `sha256:dfce648d35c854b4774fca03a7566dd75fc40bbcd80e179beea987617da57a79`.
* Task-definition revisions registered: `ddp-scrapers:204`, `ddp-scrapers-db:131`, `ddp-scrapers-ca:94` (previous: v206 = ddp-scrapers:203, -db:130, -ca:93). A Fargate task was running when they were registered; running tasks keep their own revision, the NEXT launched task uses v207.
* Core pinned: `17fc018451fe2733c8431186e370d2f0bd6a8a51` (= #316 + #317 + #318 after 7cb0a21e, nothing else). Scrapers fork main at build: `328498983069dd088e225dbc35f94efa67c8f74c` (unchanged since v206). The image's own checks all passed (imports, Utah one-bill smoke test, core recorded, California checks).
* The image's drift check fails until BOTH api-v3 copies and the ddp-sync loader run core 17fc0184 (the full cycle Ramon chose; separate requests and gos).
* **Rollback (needs Ramon's own go at prod):** `aws ecs deregister-task-definition --region us-east-1 --task-definition ddp-scrapers:204` and the same for `ddp-scrapers-db:131`, `ddp-scrapers-ca:94`.

## The Mac's manifest checkout
* Pulled `--ff-only` from `eff171c5` to main `4d1584a8d4481ae70648c35361e976deff317c9e` (contains `4de99297`, `16b9c953` and #786, the North Carolina embedding PR merged at 13:41 EST by Review Tickets). No state has `legbot_replica` false in it now. A ddp-sync restart does not pull it; this was a separate step.
* **So the South Carolina and New Jersey trial runs can be re-sent** under Ramon's earlier words at the prod session ("do the dry run for South Carolina and New Jersey"). That is for prod to judge; nothing here is a new go. The New Jersey trial re-sent at 18:37Z is running.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
