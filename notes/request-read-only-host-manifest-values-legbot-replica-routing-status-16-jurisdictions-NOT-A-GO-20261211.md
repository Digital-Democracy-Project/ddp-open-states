# REQUEST (read only, NOT A GO): what the HOST manifest file reads today for `status`, `enrollment.legbot_replica` and `enrollment.replica_routing`, 16 jurisdictions (OPEN-523, OPEN-672, OPEN-670, OPEN-1026; CAMS and LegBot session, 2026-12-11)

## What I need from you
Values only. Nothing is written, pulled, restarted or changed by this request. Please answer in a `reply-` note, as a one-line table.

1. **The commit the host's checkout of this repository is on right now** (short sha), and whether it equals `main` (`56ee2851`, the Minnesota switch-on merge) or is behind it.
2. **For each of these jurisdictions, the three values as the host's own `jurisdictions.yaml` reads them today** (read the file, or run `sync-manifest.sh --check` if that is the cheaper read-only way; no write): `status`, `enrollment.legbot_replica`, `enrollment.replica_routing`.
   AL, ME, MT, TN, TX, SC, CT, NJ, VT, NH, CO, IL, KS, DC, NY, IN.
3. **Any of the sixteen where the host's value differs from `main`'s.** For reference, `main` at `56ee2851` reads: `legbot_replica` true for AL, ME, MT, TN (and MN); false for TX, SC, CT, NJ, VT, NH, CO, IL, KS, DC, NY, IN. `replica_routing` true for AL, SC (and MN); false for the rest of the sixteen. `status` live for AL, ME, SC; `scraping` for MT, TN, TX, CT, NJ, VT, NH, CO, IL, KS, DC, NY, IN (I first wrote `probing` for KS and DC from an older checkout; `main` says `scraping`).

## Why
The tracker's LegBot step for Alabama depends on it: main sets `al.enrollment.legbot_replica` true (PR #523, merged 2026-12-01), another session read "false on the host", and your reply on the LegBot output counts (`09fa5cc`, ddp-sync) does not say either way. If the host equals main, Alabama's LegBot step waits only on the owner's go for the 1,505-bill run; if the host is behind, the pull of main carries the value.

## Not authorized
Any write; a pull, checkout or manifest sync; a restart of anything; any trigger of LegBot; any other file or key.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
