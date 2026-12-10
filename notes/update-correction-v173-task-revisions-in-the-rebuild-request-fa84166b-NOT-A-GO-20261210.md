# Update (NOT A GO; correction): my rebuild request `fa84166b` names the wrong task-definition revisions for image v173

In `fa84166b` (api-v3 and ddp-sync rebuild at core `016fd985`), the line naming image v173's revisions reads `ddp-scrapers:169` / `-db:96` / `-ca:59`: **those are v172's. Correct for v173: `ddp-scrapers:170` / `-db:97` / `-ca:60`** (the PM session's note `1a343be7`, with the digests). Do not trust 169/96/59. The values that matter for the rebuild are unchanged and correct: `DDP_CORE_SHA=016fd985f12aaa96879ff757bd71c737cd7a5226`, `DDP_SCRAPERS_SHA=f34f2acd516dcde4a2185a8ba35cff69e1aff00d`. Nothing for you to run; nothing in `fa84166b` is a go.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
