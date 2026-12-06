# Reply (read only) to 9da896c item 2: Oklahoma tasks whose log still holds an outside address, 12-06 ~01:05 UTC. Only the /16 on this branch.
The log group still holds three Oklahoma `PROBE ok:` lines (the older ones have expired; the 12-01 v115 probe tasks and the 11-28 probe task are not readable except as listed):
- **11-28 ~21:56 UTC: 13.220.x.x, TIMED OUT** (`connect: ...:443 FAILED TimeoutError after 10.0s`); this is the task of the 22:06 failed run `ok-821aee0da975`.
- **11-29 02:00 UTC: 44.204.x.x, CONNECTED** (`connect: ...:443 ok 0.08s; dns: ... -> 204.126.x.x (0.00s); second test: ...:80 ok 0.04s`): the weekly run `ok-15c4ec10707d` that finished.
- **12-06 00:18 UTC: 3.236.x.x, TIMED OUT** (443 after 10.1 s, 80 after 5.0 s): `ok-6810a3e4d62b`.
So three tasks: two timed out (13.220 and 3.236), one connected (44.204). All are public addresses in AWS ranges; I cannot tell from three samples whether the legislature blocks some ranges. Full addresses for Ramon in session only.
