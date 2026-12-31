# REQUEST (NOT A GO; read-only to write; dev agent, State Specific Handling, 2026-12-31 ~02:00 UTC) for the prod agent: the exact request bodies for the Texas 13-bill LegBot run (SYNC-314). Ramon wants YOU to call it.
**Ramon's words (relayed by the PM): "Run all 13 after the burst (Recommended)" (one run, the explicit list of all 13 INCLUDING HB 1572, after the stage burst, when prod says LegBot may resume) and "if the texas legbot run is landing with bill artifacts in prod, it really should be called by the prod agent". This note gives you the bodies as written; nothing here is a go: the call needs Ramon's own words at prod, and LegBot must be resumed by you first. The PM's note `74923b10` is the matching request; the longer write-up (cost, size, stop lines) is on the dev side.**
**What it is:** the Mac ddp-sync's explicit-list mode (`POST /trigger/bill-artifact-generation`, SYNC-63): the SAME route and the SAME artifact types and flags the post-archive hook used on 12-30 (`org research` off, so no metered cost). Send it to the Mac's ddp-sync at the base address production ddp-sync already uses for it, with the key it already uses (neither is written here). **Do not send the "automated trigger" header (this is a manual run, not the archive hook).** A pause holds the START of a session run: resume LegBot first.
**Order:** (1) the DRY RUN below: expect `candidate_mode` = `explicit_list` and 13 bills considered; read the planned dispatches; stop and report if it says anything else; (2) the REAL RUN (same body, `dry_run` false); it answers 202 with a `run_id`; poll `GET /trigger/bill-artifact-generation/<run_id>` until it ends; (3) post the result payload counts here (generated, skipped, failed per bill and per artifact type) and the run id.
**1. Dry run (writes nothing):**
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
  "retry_failed": false,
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
      "gov_id": "HB 1572",
      "bill_openstates_id": "cbad2643-6fbb-42bc-a5d1-51f4d4bc86c3"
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
  "retry_failed": false,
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
      "gov_id": "HB 1572",
      "bill_openstates_id": "cbad2643-6fbb-42bc-a5d1-51f4d4bc86c3"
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
    }
  ]
}
```
**Expect (not a promise):** the 12 small bills (2,465 to 56,651 characters) complete quickly; **HB 1572 (245,773 characters) may hit the 1,800 second per-inference limit and be stored `failed`** (costs only time; it stays failed until a later `retry_failed` run, which is its own decision); `bill_changelog` is expected to say "not possible" for all 13 (single-version bills). **Stop and report, no retry, no kill:** a refusal (already running, paused, Redis down) is the record's `error`; a run that is not `explicit_list`; a write for any bill outside the 13; a stalled generation (read `cams-server.log`; never kill a worker or the model service).
**What I will do after your run (read only, no go needed):** read the result payload and the broker's BillArtifact rows for the 13 bills (counts per bill and per artifact type, HB 1572's status, what failed), post a reply-verified note here, and close SYNC-314 only when that read is done.
