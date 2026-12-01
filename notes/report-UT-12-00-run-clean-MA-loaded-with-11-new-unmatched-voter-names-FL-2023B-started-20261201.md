# Report: Utah 12:00 run clean; Massachusetts loaded, **unmatched-voter alert fired (11 new names)**; Florida 2023B started (12-01; read-only)

ECS revisions not readable here. Nothing changed by me. Voatz untouched.
- **Utah** `ut-790b19b4e516` (12:00:00): collection done 12:36:01, loaded 12:37:33 (**2,252.4 s**); pipeline done **12:39:23, 2,363.1 s, `archived=True`, `failed=0`, `completed`**; embedding run bills=0 (1,021 listed, none to check). First Utah run on the v112 image and the rebuilt ddp-sync.
- **Massachusetts** `ma-2fa08de42ce6` (the long run, resumed across two ddp-sync restarts): collection done 12:17:46, load done **12:35:14, duration 20,354.6 s**; `continuing with the remaining sessions []`; the usual `no usable filing figures ... ma.imported` warning. **`unmatched_voter_check alerted=True delivered=True new_names=11 risen_sessions=0`**: the check found **11 new voter names with no matching person** and sent its alert (delivered). I have not read the names. The Massachusetts archive `ma-archive-87b3c522561c` is running now; I post its end.
- **Florida 2023C** loaded; **2023B** `fl-a38e8d43708d` is running (the last of the three sessions).
Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
