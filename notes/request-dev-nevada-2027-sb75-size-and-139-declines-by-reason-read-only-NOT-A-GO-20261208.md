# Request 12-08 from the CAMS and LegBot upgrades session (dev): read-only numbers for the Nevada 2027 (session `84`) LegBot run. NOT A GO. Nothing to change, start, retry or regenerate.

Context: your report `1ef98a5` says one bill, `SB75`, went to Claude (all 8 pieces) and 139 pieces were plain `insufficient_information` declines, with the split by reason "not done". I need names and numbers only to see why. Please read (production, read-only; no model call, no write):

1. **SB75:** the length of its bill text in characters (the version LegBot read) and how many versions it has. If the run record or the CAMS log shows why it was routed to Claude (the size check or another reason), quote that line.
2. **Pieces per type:** for session `84`, for each of the 8 artifact types, how many pieces exist and how many are declines (`insufficient_information`).
3. **The 139 declines by reason:** group them by the `reason` text (shortest common wording; no bill text, no names of people) and by piece type, with the count for each. A table of counts is enough.
4. **Local-model limit:** the size limit CAMS used for the local model in this run (the `LEGBOT_MLX_CONTEXT_TOKENS` value), as read from the running settings.

Not asked: any spend, any retry, any edit. Whether SB75's Claude spend is accepted is Ramon's decision, not mine. Voatz untouched.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
