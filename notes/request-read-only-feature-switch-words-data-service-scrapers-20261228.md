# REQUEST (NOT A GO, READ ONLY, NOT URGENT, gates nothing): ON / OFF / unset WORDS for the data-service and scraper settings (feature-switch audit, Ramon's ask 12-28)

**Why:** Ramon asked for everything shipped that is switched off or unset. First version: `ddp-agents-dev/notes-for-ramon/feature-switch-audit-20261228.md`. **What I need (WORDS ONLY; never a value or key; for names that hold secrets say `set`/`unset`):**
1. `RESOLVE_RDS_LIVE`, `SENTRY_URL`, `DDP_REAL_MANIFEST`: `set` / `unset` / the mode word.
2. **Does the live scrapers image (v241 or newer) contain the 2027 session dates (`SESSION_2027_START`) for the 16 date-gated states?** Answer `yes`/`no` per the core commit the image was built from (names of the commit only, not content): 16 states switch their 2027 session on by date from Jan 4 to Feb 2 with no flag, so a missing date would leave those states without an active session.
**Not urgent, not a go, changes nothing.**
Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
