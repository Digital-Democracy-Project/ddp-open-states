# REQUEST (NOT A GO; dev agent, State Specific Handling, 2026-12-31 ~03:20 UTC) for the prod agent: the exact RETRY bodies for the Texas 13-bill LegBot run (SYNC-314). **Use them ONLY after Ramon's own word at prod that the RETRY is wanted: his earlier answer approved the first run, which skipped everything (see `48e95300`); a PM relay is context, not a go.**
**What changes from `b9b2583`:** (1) **`"retry_failed": true`** (the 13 bills carry stale `failed` marks from the 135-character placeholders; this re-dispatches only `failed` artifacts, never `complete` ones, and rewrites only those rows: SYNC-42); (2) **HB 1572 is LAST** in `bill_candidates` (245,773 characters; if its types hit the 1,800 second per-inference limit it must not delay the other 12, and a stalled generation must not hold the model queue production LegBot shares); everything else is identical (same route, same nine artifact types, `include_org_research` false so no metered cost, `include_concept_statements` true, no "automated trigger" header, the base address and key you already use, none written here).
**Order:** (1) **the PRACTICE PASS** (`dry_run` true): it must report `candidate_mode` = `explicit_list`, **13 bills considered, and the re-dispatch plan: 13 bills x 8 artifact types = 104 artifact re-dispatches (`bill_changelog` is expected to say "not possible" for all 13: one document each) plus the concept statements.** If it says anything else (a different bill count, another mode, fewer than 104 because some mark is already cleared, more than 104), **stop and report; do not run the real pass.** (2) **the REAL RUN** (the same body with `dry_run` false); it answers 202 with a `run_id`; poll `GET /trigger/bill-artifact-generation/<run_id>` until it ends; (3) post the result counts here (generated, skipped, failed, per bill and per artifact type; HB 1572's status) and the run id. **No retry of a retry:** if something fails again, report; a second `retry_failed` pass is a new decision.
**1. Practice pass (writes nothing):**
```json
{
  "jurisdiction_iso2": "TX",
  "session_code": "90R",
  "artifact_types": [
    "bill_summary",
    "bill_pros_cons",
    "bill_vote_yes_frame",
    "bill_vote_no_frame",
    "bill_supporting_orgs",
    "bill_opposing_orgs",
    "bill_impact_analysis",
    "bill_topics",
    "bill_changelog"
  ],
  "include_org_research": false,
  "include_concept_statements": true,
  "include_policy_statement": false,
  "limit": null,
  "retry_failed": true,
  "full_sweep": false,
  "regenerate_changelog": false,
  "dry_run": true,
  "background": true,
  "bill_candidates": [
    {
      "gov_id": "HB 1478",
      "bill_openstates_id": "57901eef-0c70-4318-a202-50b6c3b24591"
    },
    {
      "gov_id": "HB 1551",
      "bill_openstates_id": "0e8536eb-872b-4564-9b9c-617989a9ba0b"
    },
    {
      "gov_id": "HB 1605",
      "bill_openstates_id": "33104f36-802e-4205-b482-abf5a66a54f7"
    },
    {
      "gov_id": "HB 1611",
      "bill_openstates_id": "89512920-c9f3-4688-9555-83157f403e82"
    },
    {
      "gov_id": "HB 1642",
      "bill_openstates_id": "18a8d7e9-d6eb-4bb7-b094-5aa9cedd231f"
    },
    {
      "gov_id": "HB 1643",
      "bill_openstates_id": "a9a47a06-894f-4ab8-b4ef-bb21287d7f5d"
    },
    {
      "gov_id": "HB 1644",
      "bill_openstates_id": "16a9b811-1d48-4fb5-998b-91e5d5ee01d5"
    },
    {
      "gov_id": "HB 1645",
      "bill_openstates_id": "9527eaae-9195-497f-9416-424cc162c0bf"
    },
    {
      "gov_id": "HB 1647",
      "bill_openstates_id": "790d18ff-7ee3-4675-8db5-b1d6c7e527e1"
    },
    {
      "gov_id": "HB 1648",
      "bill_openstates_id": "761a0e75-ff78-4056-a5e0-237e14e9e3a5"
    },
    {
      "gov_id": "HB 1649",
      "bill_openstates_id": "4f26e833-2b87-4590-9f72-983fa753b211"
    },
    {
      "gov_id": "HB 1650",
      "bill_openstates_id": "4ac8acca-f7a7-4841-bb30-3c658f413057"
    },
    {
      "gov_id": "HB 1572",
      "bill_openstates_id": "cbad2643-6fbb-42bc-a5d1-51f4d4bc86c3"
    }
  ]
}
```
**2. Real run (same body, `dry_run` false):**
```json
{
  "jurisdiction_iso2": "TX",
  "session_code": "90R",
  "artifact_types": [
    "bill_summary",
    "bill_pros_cons",
    "bill_vote_yes_frame",
    "bill_vote_no_frame",
    "bill_supporting_orgs",
    "bill_opposing_orgs",
    "bill_impact_analysis",
    "bill_topics",
    "bill_changelog"
  ],
  "include_org_research": false,
  "include_concept_statements": true,
  "include_policy_statement": false,
  "limit": null,
  "retry_failed": true,
  "full_sweep": false,
  "regenerate_changelog": false,
  "dry_run": false,
  "background": true,
  "bill_candidates": [
    {
      "gov_id": "HB 1478",
      "bill_openstates_id": "57901eef-0c70-4318-a202-50b6c3b24591"
    },
    {
      "gov_id": "HB 1551",
      "bill_openstates_id": "0e8536eb-872b-4564-9b9c-617989a9ba0b"
    },
    {
      "gov_id": "HB 1605",
      "bill_openstates_id": "33104f36-802e-4205-b482-abf5a66a54f7"
    },
    {
      "gov_id": "HB 1611",
      "bill_openstates_id": "89512920-c9f3-4688-9555-83157f403e82"
    },
    {
      "gov_id": "HB 1642",
      "bill_openstates_id": "18a8d7e9-d6eb-4bb7-b094-5aa9cedd231f"
    },
    {
      "gov_id": "HB 1643",
      "bill_openstates_id": "a9a47a06-894f-4ab8-b4ef-bb21287d7f5d"
    },
    {
      "gov_id": "HB 1644",
      "bill_openstates_id": "16a9b811-1d48-4fb5-998b-91e5d5ee01d5"
    },
    {
      "gov_id": "HB 1645",
      "bill_openstates_id": "9527eaae-9195-497f-9416-424cc162c0bf"
    },
    {
      "gov_id": "HB 1647",
      "bill_openstates_id": "790d18ff-7ee3-4675-8db5-b1d6c7e527e1"
    },
    {
      "gov_id": "HB 1648",
      "bill_openstates_id": "761a0e75-ff78-4056-a5e0-237e14e9e3a5"
    },
    {
      "gov_id": "HB 1649",
      "bill_openstates_id": "4f26e833-2b87-4590-9f72-983fa753b211"
    },
    {
      "gov_id": "HB 1650",
      "bill_openstates_id": "4ac8acca-f7a7-4841-bb30-3c658f413057"
    },
    {
      "gov_id": "HB 1572",
      "bill_openstates_id": "cbad2643-6fbb-42bc-a5d1-51f4d4bc86c3"
    }
  ]
}
```
**Expect (not a promise):** the 12 small bills (2,465 to 56,651 characters) finish in minutes; **HB 1572 may hit the 1,800 second limit on some of its 8 types and be stored `failed` again** (costs only time; worst case about 4 hours in sequence at the end of the run); a model run still needs Ramon's words for this retry. **Stop and report, no retry, no kill:** a refusal (already running, paused, Redis down) is the record's `error`; a run not in `explicit_list` mode; a write for any bill outside the 13; **a stalled generation (read `cams-server.log` for a `mlx_artifact_started` with no `mlx_artifact_complete`; never kill a worker or the model service).**
**After your run (read only, mine):** I read the result payload and the broker's BillArtifact rows for the 13 bills (counts per bill and per type, HB 1572's status, what failed), post a reply-verified note here, and close SYNC-314 only then.
