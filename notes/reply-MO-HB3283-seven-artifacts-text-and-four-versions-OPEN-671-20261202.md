# Reply: the text of the seven HB 3283 artifacts and the four broker version rows (OPEN-671, OPEN-910; read-only)

Answers a4935409. Read on the production broker 12-02 ~04:55 UTC; no run, write, edit or status change; no other bill. Voatz untouched. Parts 4 to 9 stay on hold for your go-on note.

**Run:** `legbot-session-9dfbfdbd2858`, broker bill 60256 (`HB3283`, MO 2026). Every artifact below: `status complete`, `review_status approved`, `origin ai_generated`, `model_name mlx`, generated 12-01 23:39:27 to 23:39:53 UTC. **I did not judge the text.** Note that `review_status` reads `approved` on rows nobody reviewed by hand as far as I know; I did not look up how that value gets set.

**Part 2: the four broker version rows for HB 3283** (id | version_stage | version_ordinal | version_note | media_type | chunk_count | archived). The broker row has no text-length column and no 'not a bill version' column, and the text itself is not in these rows (`archive_location` is empty on all four), so I cannot give a character count from the broker.
```
92978 | introduced | 0 | Introduced | application/pdf | 0 | no
92979 | amendment | 1 | House Committee Substitute | application/pdf | 0 | no
92976 | chamber_passage | 2 | Perfected | (empty) | 0 | no
92977 | unknown | (none) | Amendment HA 1 (Adopted) | application/pdf | 0 | no
```
The row that stands out as the extra one is **92977 `Amendment HA 1 (Adopted)`**: stage `unknown` and no ordinal, unlike the other three. That is my reading of the table, not a flag the data carries. All artifacts were made from version **92976 (Perfected)**; the changelog compared **92979 (House Committee Substitute)** to **92976**.

**Part 1: artifact content, in full, unedited** (JSON artifacts are shown as stored, one line):

### bill_changelog (artifact 503252; version 92976; compare 92979)
~~~~
**From:** House Committee Substitute
**To:** Perfected

### Sections Added
- A new subsection stating that the rules in this section only apply to employees who are legally allowed to form and join labor organizations under section 105.510.

### Sections Removed
- None

### Sections Modified
- None

### Key Policy Implications
This change limits the scope of the bargaining and arbitration rules to only those public employees who have the legal right to join a labor organization.
~~~~

### bill_impact_analysis (artifact 503250; version 92976; compare None)
~~~~
{"affected_parties": [{"party": "Labor organizations", "effect": "Must meet and bargain in good faith within thirty days of being designated as exclusive representative; may select representatives for bargaining; may request a panel of arbitrators from FMCS or AAA if an impasse is reached; may seek declaratory relief, injunctive relief, and monetary damages in court if a public body makes unlawful unilateral changes; may submit bad faith bargaining claims to the board."}, {"party": "Public bodies", "effect": "Must designate representatives to meet and bargain in good faith within thirty days of a labor organization's designation; must engage in good faith bargaining; prohibited from making unilateral changes to wages, benefits, or other terms and conditions of employment subject to mandatory bargaining; may be subject to interest arbitration or board determination regarding bad faith bargaining."}, {"party": "Public employees", "effect": "Their wages, benefits, and other terms and conditions of employment are the subject of mandatory good faith bargaining and interest arbitration processes."}, {"party": "The board (State Board of Mediation)", "effect": "Assigned to appoint a mediator if parties cannot agree on one; may receive submissions regarding bad faith bargaining; may receive notifications regarding interest arbitration; has authority to promulgate rules to implement the section."}, {"party": "Arbitrators and Mediators", "effect": "Selected from panels (including US District Court neutrals, FMCS, or AAA) to resolve bargaining disputes and impasses."}], "fiscal_or_programmatic_effects": "The bill establishes new procedures for mediation and interest arbitration. It specifies that the costs of the arbitrator and court reporter shall be borne equally by the labor organization and the public body. It also notes that any attorney's fees accrued are the responsibility of the party accruing them.", "effective_date": null}
~~~~

### bill_pros_cons (artifact 503247; version 92976; compare None)
~~~~
{"pros": ["Provides a structured, time-bound process for resolving bargaining impasses through mediation and arbitration, preventing indefinite stalemates.", "Establishes clear definitions and expectations for 'good faith' bargaining to ensure sincere negotiations.", "Protects employees from unilateral changes to wages, benefits, or working conditions by public bodies during negotiations or after contract expiration.", "Grants labor organizations legal recourse, including declaratory relief, injunctive relief, and monetary damages, in the event of unlawful unilateral changes."], "cons": ["May impose significant costs on public bodies through mandatory interest arbitration, including the shared costs of arbitrators and court reporters.", "Limits the autonomy of public bodies by potentially forcing them into binding arbitration decisions regarding wages, benefits, and other employment terms.", "Creates potential legal and financial liability for public bodies through the provision allowing for monetary damages in state or federal court for unilateral changes."]}
~~~~

### bill_summary (artifact 503246; version 92976; compare None)
~~~~
This bill sets rules for how government groups and labor unions negotiate work contracts. It says they must bargain in good faith and meet within 30 days of being chosen. If they can't agree on pay or benefits within 180 days, they must use a mediator or an arbitrator to settle the dispute. It also stops the government from making sudden, one-sided changes to worker rules. The goal is to prevent long arguments and ensure fair, organized negotiations for public employees.
~~~~

### bill_topics (artifact 503251; version 92976; compare None)
~~~~
**Primary:** Employment

- Employment
- Government
~~~~

### bill_vote_no_frame (artifact 503249; version 92976; compare None)
~~~~
Vote No on this bill if you want to keep current rules for how public employees and their unions negotiate pay, benefits, and work conditions.
~~~~

### bill_vote_yes_frame (artifact 503248; version 92976; compare None)
~~~~
Vote Yes on this bill if you want to set rules for how public employees and their employers negotiate pay, benefits, and work conditions through mediation and arbitration.
~~~~

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
