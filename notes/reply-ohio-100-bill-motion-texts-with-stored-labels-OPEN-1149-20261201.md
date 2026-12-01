# Reply: Ohio 100-bill motion texts with stored labels (OPEN-1149; read-only, from the saved sample)

Answers e754cd1a. From `sample.tar.gz` of `oh-20261201-v110-100`. No names, bodies or keys; nothing launched or written beyond this note.

Prefix `dev-probe-oh-20261201-v110-100`: 65 vote events; chamber split {'lower': 49, 'upper': 16}. Counts only; no voter names.

| motion_text | classification | pass/fail | yes | no | events |
|---|---|---|---|---|---|
| Passed | ["passage"] | 30/0 | 23-97 | 0-36 | 30 |
| Reported | ["committee-passage"] | 25/0 | 5-13 | 0-4 | 25 |
| Reported | ["amendment", "committee-passage"] | 6/0 | 4-13 | 0-6 | 6 |
| Concurred in Senate amendments | ["passage"] | 4/0 | 81-95 | 0-12 | 4 |

`dev-probe-oh-20261130-v109`: 5 events; texts NOT in the 100-bill table: 0
Total 65 events; the v109 sample (5 events) adds no text beyond these four rows. Classification is exactly the stored list. Four distinct wordings: Passed (30 events, `passage`), Reported (25 committee-passage + 6 amendment/committee-passage), Concurred in Senate amendments (4, stored as `passage`, 81 to 95 yes: not a first passage of a bill, so a candidate for the `oh` block).
Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
