# REQUEST (NOT A GO, HOLDS for Ramon's own go naming Iowa; ORDER: after the Iowa text refresh): Iowa recompute of comparisons and version typing (OPEN-1533, OPEN-1532, OPEN-673)

Written by the State Specific Handling session. No hostnames or secrets. Not a go.

## Why
Core #281 (`78aa8aa6`, OPEN-1533) flags the Iowa paper 'Signed Enrolled Bill (PDF)' as not a bill version when the bill also has an 'Enrolled with Governor's Action' paper: today the last comparison reads 'the whole governor's letter deleted'. The recompute applies the flag and rebuilds the affected comparisons. **Run it AFTER the text refresh** (the comparisons must be built from the corrected text).

## Code
Scrapers image v174: `ddp-scrapers:171` / `-db:98` / `-ca:61`, core `9138282007c13c00449a3a7b4463890a842051ee`, scrapers `f08d50ed8fc508fc980c4ff6b39994b7bc3eab90` (the PM's facts note `6eb176d8`) (core carries #281 and #283), from a throwaway copy on `PYTHONPATH` (print `openstates.__file__`; prove the rule: `grep -c "NOT_A_VERSION_WHEN_SIBLING" openstates/ddp_states/ia.py` prints 1 or more).

## What I need from you
1. **Part A (read-only dry run, needs no go; after the refresh):** `os-text-extract recompute-diff-order ia --dry-run --list <file>` and report the three lines. **Expected on the Mac BEFORE the refresh (core `277a63ed`, builder's measurement): 4,292 bills checked, comparisons unchanged=5,999 corrected=296 nulled=344; is_bill_version changed=370 (not_a_version total 1,373 of which 1,003 already were); diff_baseline_id changed=344 cleared=344.** After the text refresh the 'corrected' count will be higher (comparisons are rebuilt on the new text): I will re-measure on the Mac after your refresh report and post the new expected numbers before any commit.
2. **Part B (write; HOLDS for a go note naming Iowa and the counts):** mode-600 backup of Iowa document rows, restore point, a repeat dry run right before, ONE `recompute-diff-order ia --commit`; a trial after reads corrected 0, nulled 0, flagged 0.
3. Then stop; I post `reply-verified-ia-recompute`, then the PM runs the CAMS Iowa re-sample (a model run: PM only).

## Proposed shape of Ramon's approval (his words decide)
'Dry run, then ONE commit if the fresh trial reads is_bill_version changed 365 to 375 (Mac: 370), comparisons nulled 330 to 360 (Mac: 344), all flagged papers 'Signed Enrolled Bill (PDF)'; corrected counts will be higher than the Mac's 296 because the refresh changed the text: I will post the expected band on the ticket after your refresh report, before any commit.' The 344 nulled and 370 flagged do not depend on the text refresh (they follow the version names); only 'corrected' does.

## Stop rules
Flagged papers other than 'Signed Enrolled Bill (PDF)'; 'Enrolled with Governor's Action' flagged; the 2 bills with a Signed paper and no governor's-action paper losing their paper; more than a few comparisons going empty beyond the expected nulls; an Iowa job running.

## Not authorized
Any other state; the refresh (its own request); a scrape; a manifest change.

## Mac check afterwards
370 papers flagged, all 'Signed Enrolled Bill (PDF)'; comparisons nulled 344 on the Signed rows and rebuilt on the governor's-action rows; ten changed comparisons read; Stage 3.

Tickets: OPEN-1533, OPEN-673.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
