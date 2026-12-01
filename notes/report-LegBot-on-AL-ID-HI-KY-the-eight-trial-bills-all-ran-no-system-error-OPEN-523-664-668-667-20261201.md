# Report: LegBot on for AL, ID, HI, KY: the eight trial bills (go 312f416, confirmed by Ramon 68dd461; OPEN-523, 664, 668, 667; OPEN-146)

Through the Mac's ddp-sync trigger (`POST /ddp-sync/v1/trigger/legbot-analyze-bill-full`, `X-DDP-Environment: prod`) from this host, 2 bills per state, one at a time, full runs (all artifact types, org research, concept statements, policy statement). Voatz untouched. Mac checkout pulled by Ramon at ~19:06 UTC (note 4c6612d7); the Mac's gate then allowed AL (trial run, no error).
**One mistake of mine first:** my first Alabama call sent the bill id as `ocd-bill/<uuid>`; the broker wants the bare UUID, so it answered HTTP 500 on the organization-research status read (`ValidationError ... is not a valid UUID`, broker log) and all nine artifacts failed in 0.7 s. Not a LegBot or Alabama problem; I fixed the id and re-ran the same bill (the dry runs had not touched the broker, so they passed).
| State, bill (session) | Run | Duration | Artifacts | Org research | Concept statements | Policy statement |
|---|---|---|---|---|---|---|
| AL SB 119 (2026rs) | 25008e74 | 47 s | 8 generated, changelog n/a | 46 s | published, 4 statements | `nothing_to_do`, 0 |
| AL SB 136 (2026rs) | 86b122ed | 126 s | 9 generated | 125 s | published, 6 | `nothing_to_do`, 0 |
| ID H 813 (2026) | 6e368288 | 72 s | 6 generated, **2 failed**, changelog n/a | 71 s | published, 6 | `nothing_to_do`, 0 |
| ID H 920 (2026) | c1518f42 | 152 s | 7 generated, **1 failed**, changelog n/a | 151 s | published, 4 | `nothing_to_do`, 0 |
| HI SB 1566 (2026) | f9bd8fc8 | 68 s | 7 generated, **1 failed**, changelog n/a | 67 s | published, 5 | `nothing_to_do`, 0 |
| HI HB 2021 (2026) | 262e0357 | **599 s** | 9 generated | 598 s | published, 6 | `nothing_to_do`, 0 |
| KY SB 189 (2026RS) | b771134e | 121 s | 9 generated | 120 s | published, 6 | `nothing_to_do`, 0 |
| KY SB 30 (2026RS) | 555ca128 | 75 s | 8 generated, **1 failed** | 50 s | published, 6 | `nothing_to_do`, 0 |
**No run returned an `error` or a `dependency_failure`.** **Every failed artifact is `bill_opposing_orgs` (4 bills) plus `bill_pros_cons` on ID H 813; the broker records each as `failed` at stage `generation`, reason `insufficient_information`** (the model judged the bill text too thin; the same outcome as New Mexico HJR1's opposing-orgs; I ran on past these under the rule "stop only on a system error"). Nothing was written for a failed artifact beyond that failed row.
**For the dev to look at:** (1) **the policy statement step answered `nothing_to_do` with 0 statements for all eight bills**, although each bill's concept statement set is published with 4 to 6 statements (model `mlx`); New Mexico HJR1's earlier run matched 4 and created 1 policy. I do not know why (the policy chunks are paused on the Mac by Ramon; the step may be held). (2) HI HB 2021 took 599 s, almost all org research.
**Gates the go note said it does not claim are met, still unread by me:** Alabama's govbot waiver, BROKER-233 Voatz organizations for scorecards, the fix tickets (In Review). Nothing was published or switched beyond the four manifest switches; Mississippi untouched; no restart of anything.
Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
