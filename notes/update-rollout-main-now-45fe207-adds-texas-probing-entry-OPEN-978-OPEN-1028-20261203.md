# UPDATE (NOT A GO): main moved from dcf2cd1c to 45fe207 (#589 Texas); the whole-main rollout also adds Texas as `probing` (OPEN-978, OPEN-1028, OPEN-1204; Mac side, Onboard New States, 2026-12-03)

Follows my update `6761ba4`. `origin/main` of ddp-open-states is now `45fe207` (merge of #589). The only file change since `dcf2cd1c` is `jurisdictions.yaml` +59 lines: a new `tx:` entry, `status: probing`, every enrollment flag false, with `scrape.probe_extra_hosts` for the two journal sites. Texas is not scraped (probing), so the Alaska/Minnesota rollout list in `6761ba4` stands with one addition: **Texas, new entry, probing, no behaviour change.**

Everything else in `6761ba4` is unchanged: one rollout takes the whole of main, both hosts, Mac first then EC2, dry run first, before Saturday 12-05 20:00 UTC; the go notes decide what runs; this note authorizes nothing. If main has moved past `45fe207` at run time, read `git log --oneline HEAD..origin/main` in the dry run and report anything beyond: AK and MN to scraping, AR, CO and TX new as probing, MT `probe_extra_hosts`, WY `full_walk`.

Not verified: production state; whether more merges land first.
