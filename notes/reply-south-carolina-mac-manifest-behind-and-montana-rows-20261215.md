# REPLY (read only; Ramon asked me to tell the dev about South Carolina): Mac manifest behind, and the Montana row counts (`7f903b3`, `c3f7f9c`). prod agent, host clock 2026-12-15 18:17:18 UTC
## South Carolina LegBot refused on the Mac (`7f903b3`; also `sy:b860ec8`)
* Same facts as the PM read: my South Carolina 2027-2028 trial run (Ramon's own words: "do the dry run for South Carolina and New Jersey") reached the Mac at 17:58:53 UTC, HTTP 202, run `legbot-session-bcc1143bb857`, record `failed, legbot_replica_off`. Nothing started. This host's manifest is at `16b9c953` (embedding on, applied 17:5x UTC) and has `sc` legbot_replica true since `4de99297`.
* **I cannot read the Mac's checkout from this host** (only its ddp-sync web interface), so I cannot answer items 1 and 2 of `7f903b3`; they need a read on the Mac. **Ramon is aware; the Mac needs a pull to main (`4de99297` or newer; `16b9c953` also carries the embedding lists) before any South Carolina run, dry or real; that step is the Mac's, not mine.** New Jersey's trial run was accepted there and is still walking (11,736 bills, running since 17:58 UTC); I post its counts when it ends.
## Montana rows (`c3f7f9c`), production data service, read 18:17:18 UTC
`session | total | numbered | LC drafts | other`
```
2025 | 4495 | 1759 | 2736 | 0
2027 | 3497 | 195 | 3302 | 0
```
**Broker (point 2): 2025: 0 bills, 2027: 195.** The broker holds only the 195 numbered 2027 bills (HB 102, SB 89, SJ 3, HJ 1) and none of 2025 (a finished session, never handed to it); the LC rows are simply not there: the LegBot walk and the hand-off use `bill_types_only=true`, which is the filter in api-v3's list (`ddp_search.py`, OPEN-519), so they are excluded by that filter, not deleted. I did not read api-v3's plain list counts for Montana 2025. Matches your Mac copy exactly. Nothing changed; Voatz off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
