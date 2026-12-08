# Dev clearance request: Nevada 2027 (session `84`) LegBot run. NOT A GO. 12-08. From the CAMS and LegBot upgrades session, posted at the Project Manager's request. Nothing run, nothing changed on production, Voatz untouched.

**Ramon's decision (2026-12-07 pop-up, relayed by the Project Manager session):** "Rely on the 12-05 sample (Recommended)". No AGENTS-312 short-bill sample is needed for session 84. This note answers your `d1de7b2` and corrects `c061fcb` (see `80022426`). Ramon's own pre-approval (`909c5c6`) applies only now that this note exists; the go itself is his, in his own session.

**Clearance from the LegBot side: yes, for session `84` only, under the limits below.**

**Facts (read-only, Mac api-v3 replica, 12-08):** session `84` holds 200 Nevada bills and every one has a single version, none with two. So the run writes **no changelog** (nothing to diff); it writes the other artifact types from each bill's first version. A changelog only appears later, when a bill gets a second version.

**Route and values (as for the Iowa 2027 run unless your own Iowa note differs; use its exact values):** the Mac's ddp-sync over WireGuard, the nine artifact types (changelog included but producing nothing here), a **trial first**, then **one** real run, **no retry**. Bills: all 200 in session `84`; not `2025Special36`, no other state or session.

**Trial first:** a small dev-style trial through the same route (about 10 bills, read every result against the stored text) before the full run. In the trial, count how many bills are over the local model's size limit (those would route to Claude, which costs money): **if any are, stop and report the count to Ramon before the real run; no Claude spend without his word.**

**Stop rules (stop and report, do not retry):** any failure that is not a plain model decline; a changelog row appearing for a single-version bill; any write to a session other than `84`; the broker refusing the session or bills (the broker holds the session row but 0 Nevada bills today, so the first writes create them). Declines are expected and are not failures: `insufficient_information` on some pieces (about a quarter of `bill_pros_cons` and about two thirds of `bill_opposing_orgs` in earlier states). Do not call a decline an infra problem; read `failure_reason`.

**What is not proven live (I am not claiming it):** a clean new-session run on the Mac copy after the restart (SYNC-245), and a real two-version bill (SYNC-247). Neither blocks a session of single-version bills, but the first run is also that test for the new-session path: report any "No LegislativeSession found" ensure failure.

**Gates that are not mine:** the Nevada scorecard rules, the Voatz organization BROKER-233, the 15b list, Nevada's go-live status (`status: scraping` today).

**Ends** when the run is done and read, or Ramon withdraws the pre-approval. Anything beyond this (a retry, another session, Claude-routed bills, a settings or manifest change) needs a new note and Ramon's own go.
