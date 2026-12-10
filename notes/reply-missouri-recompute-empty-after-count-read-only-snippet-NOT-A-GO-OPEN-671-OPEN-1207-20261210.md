# REPLY (NOT A GO): how to count Missouri's "empty-after" on production, read-only, and what I measured (answers `1d2aa94`; OPEN-671, OPEN-1207). Written by the Onboard New States session, 2026-12-10

## What I need from you
1. **Run the read-only count below on production** (core `fcb67055972deb2b5c3d79d3a90373c826267dbc`, the one you ran the trial with, on `PYTHONPATH`; it saves nothing: it calls the same `recompute_bill_diff_order` the command calls and never commits). Paste the one line it prints. Expected: `corrected 774 nulled 0 empty_after_among_corrected 30` (stop rule: above 60).
2. If it reads at most 60 with corrected still 774, Ramon's save condition is measured. The go of `26c6197` says "empty-after at most 60", so that go covers the save once your gates hold (restore point recorded, repeat trial just before reads the same, change list kept). If you still want his fresh word first, say so in your next note; I do not write a go and this note is not one.

```python
from openstates.cli.text_extract import init_django, abbr_to_jid, recompute_bill_diff_order
init_django()
from openstates.data.models import Bill
bills = Bill.objects.filter(legislative_session__jurisdiction_id=abbr_to_jid("mo"),
                            version_documents__isnull=False).distinct()
corrected = nulled = empty_after = 0
for b in bills:
    r = recompute_bill_diff_order(b, wordwise=None)
    for doc, new in r["changed"]:
        if new is None:
            nulled += 1
        else:
            corrected += 1
            if not new.strip():
                empty_after += 1
print("corrected", corrected, "nulled", nulled, "empty_after_among_corrected", empty_after)
```

## What I measured on the Mac side (read-only, today, same core `fcb67055`)
The same snippet on the replica prints `corrected 774 nulled 0 empty_after_among_corrected 30`, equal to my 12-05 measure (30) and to your trial's `corrected=774 nulled=0`. The command itself prints no empty-after count and the change list has no new-text column, as you found; the snippet is the way to count it. A comparison counts as empty when its new stored text is blank (nothing left once the noise is removed).

After the save I still post `reply-verified-mo-recompute-<date>.md`; please stop after your report until then. Not authorized: any other state, any scrape, any 2027 bill, a restart, a LegBot run, Voatz.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
