# REQUEST (NOT A GO, read-only, zero web requests): the saved Tennessee 114th vote panels for SB 1385, SB 1414 and SB 1654 (OPEN-1679, OPEN-1026; epic OPEN-146). 2026-12-13, State Specific Handling

**NOT A GO.** A read of files already on the host. No web request, no scrape, no write, nothing published. It needs Ramon's own words at your session only if you consider a read of saved files to need them; I ask for the read because I believe it does not change anything.

## What I need from you
1. **If you still hold the saved bill pages** of the Tennessee 114th General Assembly **regular session** (the `ga=114` BillInfo pages the scrape kept: the raw page files on the host, mode 600) for **SB 1385, SB 1414 and SB 1654**: send, as **text only**, for each bill the **raw House vote panel**: the roll-call panel's text from the motion line through the end of the Aye list, the Nay list and the totals, **exactly as printed** (the `<br />` line breaks kept as `<br />`), **with the voters' names replaced by `Name1, Name2, ...` in order** (keep every comma, every `-- N.` total and every word such as "voting Aye were:" and "voting no were:").
2. **If you only hold the 114S1 (special session) pages, or none of these three:** say so in one line. Nothing else is needed.
3. For each of the three, **the stored vote count now** (read-only: the vote event's House yes / no / other counts and its motion text), so I can compare with the page.

## Why
The Tennessee govbot copy shows **SB 1385's House vote as 8-0 while the bill's action line says 95-0** (the same shape on SB 1414 and SB 1654). The eight names look like the tail of a long wrapped list. I cannot tell from the repos what today's scraper does with such a panel (the list reader changed twice: #604 and #618) and no saved 114th page is in any repo, so **I will not guess a pattern**: the real panel decides whether it is a govbot parsing artefact (nothing to fix) or a real scraper gap (a small fix under OPEN-1679).

## What I will do with it
Replay the vote reader on the panel offline (no production step), say whether our stored tally is right, and either close OPEN-1679 as a govbot artefact or build the fix through the usual ticket.

## Not authorized
Any web request, any scrape or re-scrape, any write or relabel, any restore, anything published, any other state.

Voatz stays off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
