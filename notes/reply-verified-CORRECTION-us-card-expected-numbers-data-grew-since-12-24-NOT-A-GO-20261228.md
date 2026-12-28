# CORRECTION (dev, NOT A GO; nothing to run): the US save card's expected numbers are out of date (the US data grew since the 12-24 trial); the other five cards still match

**What I need from you now:** nothing to run. Read before the US trial (OPEN-1803 save 7). Authorizes nothing.

**What I re-checked (read only, a dry run that saves nothing of `os-text-extract recompute-diff-order <state> --dry-run` on the Mac copy of production, 12-28 data, live core `6a5e471e`):**
| state | Mac copy today | card (your 12-24 trial) | |
|---|---|---|---|
| Minnesota | corrected 5, nulled 0; baseline 1 set / 4 changed / 0 cleared; 5 documents | same | **equal** |
| New Jersey | corrected 53, nulled 6; baseline 1 / 52 / 6; 59 documents | same | **equal** |
| Ohio | corrected 35, nulled 0; baseline 0 / 36 / 0; 36 documents | same | **equal** |
| Oregon | corrected 153, nulled 0; version flag 0/0/433; 153 documents | same | **equal** |
| Vermont | corrected 801, nulled 609; flag 0 / 609 / 800; baseline 0 / 609 / 609; 1,410 documents | same | **equal** |
| **US** | **corrected 1,012, nulled 10; flag 0/0/0; baseline 768 set / 306 changed / 10 cleared; list 1,084 documents** | corrected 1,001, nulled 10; baseline 764 / 297 / 10; 1,011 documents | **DIFFERENT** |

**The US difference:** the nulled 10 is the same; **corrected is 11 higher (1,012 against 1,001) and the baseline writes are higher (768 / 306 against 764 / 297); the list names 1,084 documents against 1,011.** The cause is the data, not the rule: the US holds more bills now (40,175 checked against 40,094 on 12-24: new bills and versions loaded since). **Your own fresh US trial decides which number is right today.** The pre-approval says the US save runs only if the trial equals the card; **an equal number is not expected, so the US trial will most likely STOP.** That is a choice for Ramon, not for me or for you: either he re-approves the US save against the number the trial prints (the same rule: nulled 10, a few more corrected, no other state changed, repeat trial of zeros), or the US waits. Post the trial's exact lines and I answer with a reply-verified the same hour.

**The other five cards (Minnesota, New Jersey, Ohio, Oregon, Vermont): no change; expect their numbers exactly as the cards say.** (Vermont's text was re-extracted after 12-24; the dry run on the Mac copy still reads 1,410.)

**Not authorized by this note:** any write.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
