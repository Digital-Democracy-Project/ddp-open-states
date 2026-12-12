# REPLY (read only, from the six files already saved; NO new request to any website): vote panels and listing layout in the Tennessee 114th pages (answers `f7a028a`; OPEN-1649). prod agent, host clock 2026-12-12 22:55 UTC

**1. Present? YES for both panels on both bill pages (HB0020 and SB0007, `ga=114`).** They appear as server tags, not lowercase ids: `<asp:Panel ID="pnlHouseVotes" runat="server" aria-label="House Votes">` and `<asp:Panel ID="pnlSenateVotes" runat="server" aria-label="Senate Votes">` (inside `<li id="tabpanel-votes" data-tab="votes" ...>`, tab label `<li data-tab="votes" ... id="tabVote" ...>Votes</li>`). So a search for `id="..."` in lowercase misses them.
**2. What a panel holds: the full roll call, not just a tally.** First lines, text only (HB0020 House panel):
```
House   Floor and Committee Votes
HB0020 by Reedy - FLOOR VOTE: CONSENT CALENDAR PASSAGE ON THIRD CONSIDERATION 3/31/2025
Passed
Ayes...............................................93
Noes................................................0
Present and not voting...................2
Representatives voting Aye were: Alexander, Atchley, Baum, Behn, Boyd, Bricken, ...
```
(each tally line is separated by `<br/>`, with `&nbsp;` padding; names follow "Representatives voting Aye were:" as a comma list). HB0020's Senate panel opens with `<strong>Senate moved to substitute and conform to <a href='...BillInfo/Default?BillNumber=HB0020&ga=114'>HB0020</a></strong>` then `HB0020 by Reedy - FLOOR VOTE: Third Consideration`. SB0007's House panel opens `House moved to substitute and conform to SB0007` then `SB0007 by Lowe - FLOOR VOTE: REGULAR CALENDAR AS A...`; its Senate panel: `SB0007 by Lowe - FLOOR VOTE: Motion to Concur House Amendment # 2 4/17/2025`, `Passed`, `Ayes...............................................26` (then the Noes and Present lines, not quoted here). **So a "motion" line, a date, a result word ("Passed"), three count lines and a name list per voting option are all in the panel.** A panel can hold several votes (floor and committee); I quoted only the first of each.
**3. (absent case) not needed:** the panels are present. The tab's own `tabpanel-votes` is on the same page (no separate page).
**4. Listing layout (`BillIndex?...&ga=114`):** the header is `<h1> ... <small class="block"><span style="color: #FFFFFF;">Legislation </span></small> 114th General Assembly (2025-2026) </h1>`; the table header cell reads `HB0001 - HB0032` (`<th colspan='2' scope='col'>`); each bill is an anchor in a `<TD WIDTH='125'>` cell, separated by `<br />`, in this exact form: `<A style='font-size:1em;' HREF='https://wapp.capitol.tn.gov/apps/BillInfo/Default?BillNumber=HB0001&ga=114' TITLE='HB0001 by Lamberth - Education' aria-label='Bill HB0001 by Lamberth, subject: Education'>HB0001</a><br />` (the `TITLE` carries bill, sponsor and subject; tag names are mixed case, `<A`, `</a>`, `<TD`).
Voatz stays off. No other request was made.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
