# Reply: text of the Missouri sample artifacts for part 4 (9 bills): summary, every changelog, pros and cons, impact analysis (OPEN-671, OPEN-910; read-only)

Answers 05bcde8 part 1. Read on the production broker 12-02 ~15:40 UTC; no write. Voatz untouched. Part 5 (orders 11 to 30) completed at 06:04 UTC; see the end for what I did about it. **I did not judge any of this text.** Every artifact below is `complete` unless a line says otherwise; version lines are `id | stage | ordinal | note`; a changelog line names the version it describes and the version it was compared with.

## HB2897

Versions: 93003 | introduced | 0 | Introduced

### bill_impact_analysis | artifact 503432 | made from version 93003 | status complete
~~~~
{"affected_parties": [{"party": "Licensed optometrists", "effect": "They are prohibited from performing certain procedures (subdivisions 6 through 16 of subsection 1 of section 336.010) that require injections or lasers unless they complete a thirty-two-hour board-approved certification program. However, optometrists who graduated from an accredited college or school of optometry after July 1, 2020, are exempt from this certification requirement."}, {"party": "Missouri state board of optometry", "effect": "The board is tasked with approving the thirty-two-hour certification program (including didactic and clinical/laboratory experiences) and continuing to review surgical procedures to be excluded from the scope of optometry."}, {"party": "Colleges or schools of optometry", "effect": "They are responsible for presenting the thirty-two-hour certification program required for certain optometrists."}], "fiscal_or_programmatic_effects": "The bill establishes a requirement for a thirty-two-hour certification program for certain optometrists, which must be approved by the board and presented by a college or school of optometry.", "effective_date": null}
~~~~

### bill_pros_cons | artifact 503429 | made from version 93003 | status complete
~~~~
{"pros": ["Ensures a higher standard of safety and competency for optometrists performing advanced procedures (subdivisions 6-16 of subsection 1) by requiring a thirty-two-hour board-approved certification program involving didactic and clinical/laboratory experience.", "Provides a streamlined pathway for newer practitioners by exempting optometrists who graduated from accredited colleges or schools of optometry after July 1, 2020, from the additional certification requirement."], "cons": ["Imposes an additional educational and certification burden on optometrists who graduated prior to July 1, 2020, in order to perform certain laser or injection-based procedures.", "Restricts the scope of practice for older optometrists by requiring specific board-approved training from a college or school of optometry before they can perform certain diagnostic or therapeutic procedures."]}
~~~~

### bill_summary | artifact 503428 | made from version 93003 | status complete
~~~~
This bill updates the rules for what eye doctors (optometrists) can do. It lists specific tasks they are allowed to perform, like examining eyes and prescribing medicine. It also lists surgeries they are NOT allowed to do, such as LASIK or eye transplants. Importantly, it says that if an optometrist wants to use certain lasers or perform certain injections, they must first finish a 32-hour training program, unless they graduated from optometry school after July 1, 2020.
~~~~

## HB1961

Versions: 93002 | introduced | 0 | Introduced; 93001 | chamber_passage | 1 | Perfected

### bill_changelog | artifact 503427 | made from version 93001 | compared with version 93002 | status complete
~~~~
**From:** Introduced
**To:** Perfected

### Sections Added
- None

### Sections Removed
- None

### Sections Modified
- the requirements for a state to participate in the Dietitian Licensure Compact in Section 324.1810

### Key Policy Implications
The new version of the bill no longer amends Section 324.1810, which previously listed the specific requirements a state must meet to participate in the Dietitian Licensure Compact.
~~~~

### bill_impact_analysis | artifact 503425 | made from version 93001 | status complete
~~~~
{"affected_parties": [{"party": "Dietitians holding valid current licenses in other states, military branches, territories, or the District of Columbia", "effect": "May apply for a Missouri dietitian license and, if they have been licensed for at least one year, may have examination, educational, or experience requirements waived."}, {"party": "Nonresident military spouses", "effect": "May have examination, educational, or experience requirements waived for Missouri licensure within thirty days of application if they meet specific criteria."}, {"party": "Resident military spouses", "effect": "May have examination, educational, or experience requirements waived for Missouri licensure within thirty days of application if they meet specific criteria."}, {"party": "Applicants for temporary dietitian licenses", "effect": "May obtain a nonrenewable temporary license without examination by paying a fee and providing an agreement-to-supervise form signed by a licensed dietitian."}, {"party": "Licensed dietitians in Missouri", "effect": "May supervise one temporary licensee provided they hold an unencumbered license and have practiced in Missouri for at least one year; they are prohibited from supervising immediate family members."}, {"party": "Licensed Dietitians (under the Dietitian Licensure Compact)", "effect": "May obtain a 'Compact Privilege' to practice dietetics in a Remote State (a Member State other than their Home State) if they meet specific education, experience, and examination requirements."}, {"party": "Member States (States that enact the Compact)", "effect": "Must participate in the Compact Commission's Data System, notify the Commission of Adverse Actions, implement criminal history record checks (including FBI fingerprinting), and recognize Compact Privileges."}, {"party": "Dietitian Licensure Compact Commission", "effect": "A new joint government agency is established to administer the Compact, including powers to establish rules, maintain a Data System, collect fees, and oversee compliance."}], "fiscal_or_programmatic_effects": "The bill establishes the 'Dietitian Licensure Compact' and the 'Dietitian Licensure Compact Commission,' a new joint government agency. The Commission is responsible for maintaining a coordinated Data System, collecting fees from Licensees and Member States, and managing its own budget and staff. The bill also outlines requirements for Member States to implement criminal history record information procedures, including fingerprinting. The text does not state specific funding amounts.", "effective_date": null}
~~~~

### bill_pros_cons | artifact 503422 | made from version 93001 | status complete
~~~~
{"pros": ["Facilitates interstate practice of dietetics to improve public access to services.", "Provides licensure portability through a 'Compact Privilege' for qualifying professionals.", "Reduces administrative burdens on both Member States and individual licensees by eliminating the need for multiple individual state licenses.", "Supports relocating active military members and their spouses by allowing them to designate a Home State and maintain licensure status.", "Enhances the exchange of investigative, licensure, and disciplinary information among Member States to improve public safety."], "cons": ["Requires Member States to participate in and fund a coordinated Data System and the Dietitian Licensure Compact Commission.", "May result in a loss of sole jurisdiction for a state, as the Compact Commission has rulemaking authority and the power to initiate legal action against defaulting Member States.", "Requires Member States to implement specific criminal history record information procedures, including fingerprinting and FBI background checks, for Compact Privilege applicants.", "The Compact Commission has the authority to levy annual assessments on Member States to cover its operating costs."]}
~~~~

### bill_summary | artifact 503421 | made from version 93001 | status complete
~~~~
This bill creates the "Dietitian Licensure Compact" to make it easier for dietitians to work in different states. It helps professionals move between states without needing a brand-new license every time. It also helps military spouses get licensed quickly in Missouri. The goal is to give more people access to nutrition services and reduce the paperwork for dietitians. It sets up a group called a Commission to manage the system and keep track of professional records.
~~~~

## HB3010

Versions: 93007 | introduced | 0 | Introduced; 93008 | amendment | 1 | House Committee Substitute; 93004 | chamber_passage | 2 | Perfected; 93005 | unknown | None | Amendment 6673H02.02H (Distributed); 93006 | unknown | None | Amendment 6673H02.03H (Distributed)

### bill_changelog | artifact 503440 | made from version 93008 | compared with version 93007 | status complete
~~~~
**From:** Introduced
**To:** House Committee Substitute

### Sections Added
- None

### Sections Removed
- None

### Sections Modified
- the audit and rescission provision in Section 376.2102, subsection 5, which removes the rule that an exemption can be canceled if a provider increases the number of exempt procedures by more than 50% or more than 20 procedures.

### Key Policy Implications
Under the new version, a health carrier can no longer cancel a provider's exemption from prior authorization requirements just because the provider performs a large increase in the number of exempt procedures.
~~~~

### bill_impact_analysis | artifact 503438 | made from version 93004 | status complete
~~~~
{"affected_parties": [{"party": "Health carriers", "effect": "Must maintain written procedures for utilization review; must meet specific notification deadlines for determinations; must implement a prior authorization API by January 1, 2027; must provide prior authorization statistics on their websites; must report annual lists of services requiring prior authorization and aggregated data regarding prior authorization practices to the department; must include provisions in provider contracts for the continuation of prior authorization approvals for enrollees switching carriers; and must not require prior authorization for certain providers if approval rates exceed 90%."}, {"party": "Utilization review entities", "effect": "Must provide unique confirmation numbers/timestamps for requests; must accept electronic transmissions for drug benefits and health/mental health services; must implement a prior authorization API by January 1, 2027; must follow specific rules regarding prior authorization exemptions based on approval rates; and must notify providers of determinations made under section 376.2102."}, {"party": "Health care providers", "effect": "Must be notified of utilization review determinations within specific timeframes; must use the prior authorization API to submit requests for health care services (excluding drugs) starting in 2027; must use online portals for certain requests; and may be exempt from prior authorization requirements if the carrier's approval rate for their services is 90% or higher."}, {"party": "Enrollees", "effect": "Must receive notifications regarding utilization review decisions; benefit from protections regarding the validity period of prior authorizations; are protected from being billed for services for which prior authorization was in effect (subject to cost-sharing); and are protected from cost-sharing in excess of in-network amounts if a provider fails to use the required API."}, {"party": "The Department", "effect": "Must publish website locations for carrier statistics; must compile an annual report on services subject to prior authorization; and must receive annual reports from health carriers regarding prior authorization data and service lists."}, {"party": "MO HealthNet", "effect": "Is generally exempt from the provisions of sections 376.2100 to 376.2108, though Medicaid managed care organizations are considered health carriers for these purposes."}], "fiscal_or_programmatic_effects": "The bill establishes new reporting requirements for health carriers to the department, including annual reports on services requiring prior authorization and aggregated data on prior authorization requests, approvals, denials, and appeals. It also mandates the creation of a central location on the department's website to publish URLs where carriers post prior authorization statistics and requires the department to compile and publish an annual report on the scope of claims subject to prior authorization.", "effective_date": null}
~~~~

### bill_pros_cons | artifact 503435 | made from version 93004 | status complete
~~~~
{"pros": ["Increases transparency by requiring health carriers to publish annual statistics on prior authorization approvals, denials, and appeal success rates on their websites.", "Reduces administrative burden on providers by allowing exemptions from prior authorization requirements if a provider's approval rate for a specific service or all services exceeds 90% in an evaluation period.", "Protects enrollees from sudden changes in coverage by requiring that prior authorization approvals be continued for at least 180 days when an enrollee switches health carriers.", "Ensures continuity of care for chronic conditions by requiring that prior authorizations for recurring services or maintenance medications remain valid for up to twelve months.", "Protects enrollees from unexpected costs by prohibiting carriers from billing enrollees for services for which a prior authorization was in effect, subject to standard cost-sharing.", "Improves efficiency and modernization through the mandated implementation of a prior authorization application programming interface (API) for health care services."], "cons": ["May increase administrative costs for health carriers due to the requirement to implement and maintain a specific prior authorization API and publish detailed annual statistics.", "Could potentially lead to increased costs for enrollees if providers fail to use the mandated API, as the bill allows carriers to charge in-network cost-sharing amounts in such cases.", "May create complexity for health carriers who must manage and report highly granular data, including specific lists of most frequently denied services and reasons for denial."]}
~~~~

### bill_summary | artifact 503434 | made from version 93004 | status complete
~~~~
This bill changes how insurance companies review medical services before they are provided. It sets strict deadlines for insurance companies to approve or deny requests. It also requires them to use modern technology, like apps, to make the process faster. Starting in 2027, if an insurance company approves most of a doctor's requests, they may not have to ask for permission for every single service. This is designed to reduce delays and paperwork for doctors and patients.
~~~~

## HB1790

Versions: 93014 | introduced | 0 | Introduced; 93015 | amendment | 1 | House Committee Substitute; 93009 | chamber_passage | 2 | Perfected; 93010 | unknown | None | Amendment 4618H02.01H (Distributed); 93011 | unknown | None | Amendment 4618H02.02H (Distributed); 93012 | unknown | None | Amendment HA 1 (Adopted); 93013 | unknown | None | Amendment 4618H02.09H (Distributed)

### bill_changelog | artifact 503448 | made from version 93015 | compared with version 93014 | status complete
~~~~
**From:** Introduced
**To:** House Committee Substitute

### Sections Added
- None

### Sections Removed
- None

### Sections Modified
- the labeling requirements for tax ballot measures in Section 115.240

### Key Policy Implications
The changes simplify how tax ballot measures are labeled by removing the provision that allows election authorities to coordinate with each other or the Secretary of State to ensure consistent numbering across different jurisdictions.
~~~~

### bill_changelog | artifact 503454 | made from version 93009 | compared with version 93015 | status complete
~~~~
**From:** House Committee Substitute
**To:** Perfected

### Sections Added
- None

### Sections Removed
- None

### Sections Modified
- None

### Key Policy Implications
The new version makes no substantive change.
~~~~

### bill_impact_analysis | artifact 503445 | made from version 93009 | status complete
~~~~
{"affected_parties": [{"party": "Political subdivisions and special districts", "effect": "Must label ballot measures relating to taxation numerically or alphabetically only, without descriptive labels. They must also revise rates of levy following changes in assessed valuation to maintain substantially the same tax revenue, subject to specific tax rate ceiling rules."}, {"party": "Election authorities", "effect": "Required to label taxation ballot measures for political subdivisions/special districts numerically or alphabetically only."}, {"party": "Taxing authorities (including school districts)", "effect": "Must express the effect of proposed real property tax changes in ballot language in terms of real dollars owed per $100,000 of market valuation. School districts must use a blended rate for certain calculations and are subject to specific rules regarding state-assessed property and tax rate ceilings."}, {"party": "County assessors and St. Louis City assessor", "effect": "Must notify political subdivisions of changes in valuation for subclasses of real property and personal property (excluding new construction/improvements) and certify amounts of new construction and improvements to county clerks."}, {"party": "County clerks", "effect": "Must notify political subdivisions of valuation changes, keep tax rate information on file for three years, and forward notices of proposed tax rates and substantiating data to the state auditor within three days."}, {"party": "State Tax Commission", "effect": "Must certify the increase in the general price level (Consumer Price Index) to county clerks annually by February 1st."}, {"party": "State Auditor", "effect": "Must examine submitted tax rate data and findings for compliance with the law within fifteen days of receipt from the county clerk."}, {"party": "Taxpayers", "effect": "May file formal complaints with prosecuting attorneys regarding non-compliance with tax rate provisions and may bring civil class action lawsuits. If a taxing authority is found in violation, taxpayers are entitled to refunds of erroneously paid taxes (subject to a three-year lookback limit)."}, {"party": "Prosecuting attorneys", "effect": "Responsible for bringing actions based on taxpayer complaints; if they fail to act within ten days, the taxpayer may bring a civil action."}, {"party": "Attorney General", "effect": "Authorized to obtain injunctive relief to prevent a taxing authority from levying a violative tax rate if the state auditor refers a perceived violation."}], "fiscal_or_programmatic_effects": "The bill establishes new administrative responsibilities for county clerks, assessors, the state tax commission, the state auditor, and taxing authorities regarding the calculation, notification, and certification of tax rates. It also mandates a refund process for taxpayers who have erroneously paid taxes due to improper rates. It specifies that in class actions, courts may assess reasonable costs and attorney's fees against a violating taxing authority, though no attorney's fees shall be awarded to those receiving public funds.", "effective_date": null}
~~~~

### bill_pros_cons | artifact 503442 | made from version 93009 | status complete
~~~~
{"pros": ["Increases transparency for voters by requiring ballot measures for real property tax changes to express the effect in real dollars owed per $100,000 of market valuation.", "Prevents voter confusion by requiring election authorities to label taxation ballot measures numerically or alphabetically only, prohibiting descriptive labels.", "Protects taxpayers by establishing a 'tax rate ceiling' and requiring political subdivisions to revise rates to produce substantially the same tax revenue in years of assessed valuation changes.", "Provides a mechanism for taxpayers to seek legal recourse and class action lawsuits against taxing authorities that fail to comply with tax rate revision requirements.", "Ensures accountability through state auditor oversight, requiring the auditor to examine proposed tax rates for compliance with the law."], "cons": ["May place an administrative burden on taxing authorities to maintain detailed records of new construction and improvements to identify valuation increases.", "Could lead to legal complexities and costs for political subdivisions due to the provision allowing taxpayers to initiate class action lawsuits and recover attorney's fees.", "May create fiscal uncertainty for school districts due to requirements to adjust tax rate ceilings to compensate for excess revenues or loss of state aid."]}
~~~~

### bill_summary | artifact 503441 | made from version 93009 | status complete
~~~~
This bill changes how local governments handle property taxes. It requires ballot measures for new taxes to use only numbers or letters instead of descriptions. It also forces tax changes to show exactly how much more money a person would owe per $100,000 of property value. Finally, it sets strict rules for how local officials must adjust tax rates when property values change, ensuring they don't collect too much money and keeping the process fair for taxpayers.
~~~~

## HJR171

Versions: 93017 | introduced | 0 | Introduced; 93016 | amendment | 1 | House Committee Substitute

### bill_changelog | artifact 503455 | made from version 93016 | compared with version 93017 | status complete
~~~~
**From:** Introduced
**To:** House Committee Substitute

### Sections Added
- None

### Sections Removed
- None

### Sections Modified
- the provision in Section 26(b)(2)(b) regarding how tax-exempt property is counted when calculating school district debt limits

### Key Policy Implications
The change expands the types of property that can be included when calculating a school district's debt limit. Instead of only including tax-exempt property owned by a municipality for industrial development, the new version includes tax-exempt property owned by any governmental entity used for development or redevelopment purposes.
~~~~

### bill_impact_analysis | artifact 503452 | made from version 93016 | status complete
~~~~
{"affected_parties": [{"party": "Counties, cities, incorporated towns, villages, or other political subdivisions", "effect": "May become indebted in an amount not to exceed five percent of the value of taxable tangible property therein via a vote of qualified electors."}, {"party": "School districts", "effect": "May become indebted in an amount not to exceed fifteen percent of the value of taxable tangible property via a vote of qualified electors. The calculation of this limit must include property owned by governmental entities used for development or redevelopment purposes, even if those properties are exempt from taxation."}, {"party": "Qualified electors", "effect": "Will vote on the adoption or rejection of this amendment and must provide a specific threshold of votes (four-sevenths at general municipal elections, primary/general elections, or two-thirds at all other elections) to authorize indebtedness."}], "fiscal_or_programmatic_effects": "The bill establishes new limits on the amount of indebtedness that political subdivisions and school districts can incur based on the value of taxable tangible property. It also changes the calculation for school district indebtedness to include tax-exempt property owned by governmental entities used for development or redevelopment purposes.", "effective_date": null}
~~~~

### bill_pros_cons | artifact 503449 | made from version 93016 | status complete
~~~~
{"pros": ["Increases the indebtedness limit for school districts to fifteen percent of the value of taxable tangible property.", "Ensures that tax-exempt property owned by governmental entities for development or redevelopment purposes is still included in the assessed valuation calculation for determining school district indebtedness limits."], "cons": ["Allows political subdivisions (counties, cities, towns, etc.) to become indebted up to five percent of the value of taxable tangible property via voter approval.", "Requires a high threshold for approval of indebtedness, specifically four-sevenths at general municipal elections and two-thirds at all other elections."]}
~~~~

### bill_summary | artifact 503447 | made from version 93016 | status complete
~~~~
This bill asks Missouri voters to change a rule about how local governments can borrow money. It says cities, counties, and towns can borrow up to 5% of the value of their taxable property. School districts can borrow up to 15%. It also says that even if some property is tax-exempt for development projects, it still counts when calculating how much a school district is allowed to borrow. To pass these rules, a specific majority of voters must agree.
~~~~

## HB1840

Versions: 93023 | introduced | 0 | Introduced; 93024 | amendment | 1 | House Committee Substitute; 93025 | chamber_passage | 2 | Perfected; 93026 | amendment | 3 | Senate Committee Substitute; 93027 | amendment | 4 | Senate Substitute (Senate Floor Substitute); 93018 | final_passage | 5 | Truly Agreed and Finally Passed; 93019 | unknown | None | Amendment 4186H03.01H (Distributed); 93020 | unknown | None | Amendment 4186H03.02H (Distributed); 93021 | unknown | None | Amendment 4186H03.03H (Distributed); 93022 | unknown | None | Amendment HA 1 (Adopted)

### bill_changelog | artifact 503462 | made from version 93024 | compared with version 93023 | status complete
~~~~
**From:** Introduced
**To:** House Committee Substitute

### Sections Added
- An emergency clause in Section B stating that the act is necessary for the immediate preservation of public health, welfare, peace, and safety, meaning it takes effect immediately upon passage.

### Sections Removed
- None

### Sections Modified
- The definition of 'developmental disability' in Section 2, which now specifies that for people aged sixty or older, mental or cognitive disabilities do not include Alzheimer's disease or dementia-related disorders.
- The name of the agency in Section 3, which was changed from 'state highway patrol' to 'Missouri state highway patrol'.

### Key Policy Implications
The changes clarify that for individuals 60 and older, Alzheimer's and dementia-related disorders are not included in the definition of developmental disabilities for the Purple Alert System. The bill also updates the name of the state highway patrol and includes an emergency clause so the law takes effect immediately upon approval.
~~~~

### bill_changelog | artifact 503463 | made from version 93025 | compared with version 93024 | status complete
~~~~
**From:** House Committee Substitute
**To:** Perfected

### Sections Added
- A new citation for the section, naming it 'RJ's Law'.

### Sections Removed
- None

### Sections Modified
- The numbering of the subsections in Section 650.535 was shifted to accommodate the new citation.

### Key Policy Implications
This version of the bill makes no substantive changes to the requirements or the legal effect of the provisions; it only adds a name for the section and renumbers the existing subsections.
~~~~

### bill_changelog | artifact 503464 | made from version 93026 | compared with version 93025 | status complete
~~~~
**From:** Perfected
**To:** Senate Committee Substitute

### Sections Added
- A new section called 'Mason's Law' (Section 301.287) which allows Missouri residents with health conditions or disabilities that make it hard to communicate with law enforcement to apply for a special designation. This designation would be linked to their license plate number and visible to police through the Missouri uniform law enforcement system (MULES). To get this, a licensed physician or psychologist must certify that the condition is likely to last at least five years. The designation stays active for five years unless the person asks to remove it, and it can be renewed with a new certification.

### Sections Removed
- None

### Sections Modified
- None

### Key Policy Implications
This bill adds a new program called 'Mason's Law' that allows people with certain communication disabilities, or their immediate family members, to have a special notice linked to their vehicle license plates. Starting January 1, 2027, law enforcement officers can see this designation in their system to help them better communicate with the driver. The bill also maintains the existing 'Purple Alert System' (RJ's Law) for missing persons with developmental disabilities.
~~~~

### bill_changelog | artifact 503465 | made from version 93027 | compared with version 93026 | status complete
~~~~
**From:** Senate Committee Substitute
**To:** Senate Substitute (Senate Floor Substitute)

### Sections Added
- Section 161.412, which directs the Missouri commission for the deaf and hard of hearing to provide grants for services for deaf-blind children, deaf-blind adults, and training for support service providers.
- Section 209.247, which creates a statewide communication access services program to help agencies and businesses comply with the Americans with Disabilities Act. This includes creating a registry of service providers, providing training and technical assistance, and establishing a 'Communication Access Services Fund' to pay for a program manager and financial assistance/scholarships.
- Section B, which establishes that Mason's Law (Section 301.287) will take effect once a modernized vehicle and driver's license system is developed and funded.

### Sections Removed
- None

### Sections Modified
- Section 650.535 (RJ's Law), which narrows the scope of the Purple Alert System to missing persons with developmental disabilities who are believed to be unable to return to safety without assistance. It also changes the list of agencies responsible for developing the program, replacing the Department of Health and Senior Services with the Department of Mental Health and local developmental disability resource boards.

### Key Policy Implications
The bill expands support for the deaf and hard of hearing by creating a new statewide communication access services program, a dedicated fund for services and scholarships, and a registry of service providers. It also updates the Purple Alert System for missing persons with developmental disabilities to focus on those who cannot return to safety alone and changes which state and local agencies are responsible for its development. Finally, the implementation of Mason's Law is tied to the completion of a new, modernized vehicle and driver's license technology system.
~~~~

### bill_changelog | artifact 503466 | made from version 93018 | compared with version 93027 | status complete
~~~~
**From:** Senate Substitute (Senate Floor Substitute)
**To:** Truly Agreed and Finally Passed

### Sections Added
- None

### Sections Removed
- None

### Sections Modified
- the grant limit in Section 161.412
- the certification requirements for Mason's Law in Section 301.287

### Key Policy Implications
The new version of the bill removes the $300,000 annual limit on grants provided by the Missouri commission for the deaf and hard of hearing. It also updates the renewal process for the Mason's Law designation, ensuring that the certification requirements for the applicant or their family members are clearly stated during the renewal period.
~~~~

### bill_impact_analysis | artifact 503460 | made from version 93018 | status complete
~~~~
{"affected_parties": [{"party": "Missouri commission for the deaf and hard of hearing", "effect": "Must provide grants to organizations serving deaf-blind children, deaf-blind adults, and support service provider training; must establish a statewide communication access services program, maintain a registry, and administer scholarships and financial assistance."}, {"party": "Deaf-blind children and their families", "effect": "May receive services through organizations funded by commission grants, such as family support advocates and family education specialists."}, {"party": "Deaf-blind adults", "effect": "May receive assistance through grants to organizations to help establish and maintain independence."}, {"party": "Communication access service providers", "effect": "May apply for placement on a statewide registry and receive scholarships for professional development, internships, and certification testing."}, {"party": "Agencies and businesses", "effect": "May receive consultation, training, and technical assistance from the commission to comply with the Americans with Disabilities Act; may request financial assistance for communication access services."}, {"party": "Residents with communication-impairing health conditions or disabilities", "effect": "May apply to the department of revenue for a designation associated with their motor vehicle license plate to notify law enforcement of their condition (Mason's Law)."}, {"party": "Law enforcement agencies", "effect": "Must be notified via MULES of approved designations under Mason's Law; must receive guidance and education materials from the department of public safety; must follow specific protocols for responding to missing persons with developmental disabilities under the Purple Alert System."}, {"party": "Persons with developmental disabilities", "effect": "Beneficiaries of the 'Purple Alert System' designed to aid in identification and location during emergencies (RJ's Law)."}, {"party": "Department of Revenue", "effect": "Responsible for administering Mason's Law, including processing applications and notifying the Missouri state highway patrol."}, {"party": "Department of Public Safety", "effect": "Responsible for issuing guidance for Mason's Law and administering/promulgating rules for the Purple Alert System."}], "fiscal_or_programmatic_effects": "The bill creates several new programs and funds: 1) The 'Communication Access Services Fund' in the state treasury to fund a statewide communication access services program, including a program manager salary, scholarships, and financial assistance. 2) 'Mason's Law,' a designation system for residents with communication impairments linked to vehicle license plates. 3) The 'Purple Alert System' within the department of public safety to assist in locating missing persons with developmental disabilities. The bill also repeals section 161.412, RSMo, and enacts new sections 161.412, 209.247, 301.287, and 650.535.", "effective_date": "Section 301.287 takes effect as soon as technologically possible following the development and maintenance of a modernized, integrated vehicle titling and registration system; the Purple Alert System (650.535) requires development of training and alert systems before July 1, 2027; Mason's Law (301.287) begins January 1, 2027, subject to the technological condition in Section B."}
~~~~

### bill_pros_cons | artifact 503457 | made from version 93018 | status complete
~~~~
{"pros": ["Improves communication safety for residents with disabilities by allowing law enforcement to identify individuals who may have difficulty communicating through a MULES designation (Mason's Law).", "Enhances the safety of missing persons with developmental disabilities through the creation of the 'Purple Alert System' to facilitate immediate community and emergency response (RJ's Law).", "Provides specialized training for law enforcement to better understand developmental disabilities and de-escalate crisis interactions.", "Supports the deaf and hard of hearing community by establishing a statewide communication access services program and a registry of service providers.", "Provides financial assistance and scholarships for professional development and certification in communication access services."], "cons": ["The implementation of Mason's Law is contingent upon the development of a modernized, integrated vehicle titling and licensing system, which may cause delays in the effectiveness of the designation.", "The effectiveness of the communication access services program and scholarships is subject to the availability of appropriations, meaning benefits are not guaranteed.", "The Purple Alert System requires significant inter-agency cooperation (highway patrol, DOT, mental health, lottery, etc.) and mandates specific law enforcement actions, which may impose new operational requirements on local agencies."]}
~~~~

### bill_summary | artifact 503456 | made from version 93018 | status complete
~~~~
This bill creates new programs to help people with disabilities. It provides grants for deaf-blind services and sets up a statewide registry for communication access. It also starts "Mason's Law," which lets people with communication disabilities flag their license plates so police know how to help them. Finally, it creates "RJ's Law," a "Purple Alert System" to quickly find missing people with developmental disabilities. These laws aim to improve safety and communication.
~~~~

## SB1142

Versions: 93029 | introduced | 0 | 5513S.01I - Introduced; 93030 | amendment | 1 | 5513S.02C - Senate Committee Substitute; 93031 | chamber_passage | 2 | 5513S.02P - Perfected; 93028 | final_passage | 3 | 5513S.02T - Truly Agreed to and Finally Passed

### bill_changelog | artifact 503473 | made from version 93030 | compared with version 93029 | status complete
~~~~
**From:** 5513S.01I - Introduced
**To:** 5513S.02C - Senate Committee Substitute

### Sections Added
- Section 347.044, which establishes the rules and requirements for issuing certificates of good standing for domestic and foreign limited liability companies, as well as for individual domestic and foreign limited liability company series.

### Sections Removed
- None

### Sections Modified
- The provision in Section 347.186, subsection 2(4), which requires each series to be individually profiled and searchable on the secretary of state's website, now includes a deadline of January 31, 2027, for this to be completed.
- The provision in Section 347.186, subsection 4(3), which describes how a series can obtain a stand-alone certificate of good standing, now specifically references the new Section 347.044 for those procedures.

### Key Policy Implications
This bill creates a new specific process (Section 347.044) for obtaining certificates of good standing for both standard limited liability companies and their individual series. It also sets a deadline of January 31, 2027, for the secretary of state to ensure that every series is individually searchable on their business services website.
~~~~

### bill_impact_analysis | artifact 503471 | made from version 93028 | status complete
~~~~
{"affected_parties": [{"party": "Domestic limited liability companies", "effect": "May establish series of members, managers, or interests with separate rights, powers, duties, and assets; may obtain certificates of good standing."}, {"party": "Foreign limited liability companies", "effect": "May establish series with separate rights, powers, duties, and assets; may register to do business in the state; may obtain certificates of good standing."}, {"party": "Series of a limited liability company", "effect": "May have limited liability for debts and obligations if specific requirements are met (e.g., separate records, separate accounting, notice in articles of organization); may be treated as a separate entity to contract, hold title to assets, sue, and be sued; must be individually profiled, maintained, and searchable on the secretary of state's website by January 31, 2027."}, {"party": "Secretary of State", "effect": "Responsible for issuing certificates of good standing for domestic and foreign LLCs and their series; must ensure each series is individually profiled, maintained, and searchable on the business services website by January 31, 2027."}, {"party": "Members and managers of an LLC or series", "effect": "May have varying rights, powers, duties, and voting rights as established by an operating agreement; may be subject to restrictions, duties, and obligations regarding capital contributions, transfers, and fiduciary duties."}], "fiscal_or_programmatic_effects": "The Secretary of State is required to ensure that each series is individually profiled, maintained, and searchable as a business entity on the secretary of state's business services website in the same manner as a non-series entity no later than January 31, 2027.", "effective_date": null}
~~~~

### bill_pros_cons | artifact 503468 | made from version 93028 | status complete
~~~~
{"pros": ["Provides legal certainty and asset protection by allowing a series of a limited liability company to have its debts and liabilities enforceable only against its own assets, provided specific record-keeping and filing requirements are met.", "Enhances transparency and accessibility for business entities by requiring that each series be individually profiled, maintained, and searchable on the secretary of state's website by January 31, 2027.", "Offers operational flexibility by allowing series to have separate business purposes, investment objectives, and management structures (member-managed or manager-managed) as defined in an operating agreement.", "Simplifies administrative processes by allowing a series to obtain its own stand-alone certificate of good standing and to register to do business in foreign jurisdictions independently."], "cons": ["Imposes significant administrative and compliance burdens on limited liability companies, requiring the maintenance of separate and distinct records, separate accounting for assets, and specific notice requirements in the articles of organization to achieve limited liability for a series.", "Creates potential complexity in business registration and oversight, as the secretary of state must implement systems to individually profile and maintain searchable records for every series by a specific deadline.", "May lead to legal complexities regarding the distinction between the assets of a series and the assets of the parent company, requiring strict adherence to specific statutory conditions to prevent creditors from reaching general company assets."]}
~~~~

### bill_summary | artifact 503467 | made from version 93028 | status complete
~~~~
This bill updates rules for limited liability companies (LLCs) that use "series." A series is like a sub-group within an LLC that can have its own money, property, and debts. The bill makes sure these sub-groups are legally protected so their debts don't hurt the main company or other groups. It also allows these groups to get their own "good standing" certificates and requires the state to make each group searchable online by 2027. It aims to clarify how these groups operate.
~~~~

## HB1796

Versions: 93032 | introduced | 0 | Introduced

### bill_impact_analysis | artifact 503478 | made from version 93032 | status complete
~~~~
{"affected_parties": [{"party": "Communities (counties, fire protection districts, or municipalities)", "effect": "Prohibited from enacting ordinances that mandate green or excessive building design/construction practices that threaten affordability for one- or two-family dwellings, condominiums, or multiunit townhouses. They must also provide third-party codes incorporated by reference free of charge upon request and are prohibited from requiring home inspections prior to the sale of a residential property (except for new construction/occupancy permits)."}, {"party": "Exempt homeowners (resident, noncorporate owners of detached, single-family residences)", "effect": "Are exempt from certain license, certification, or testing requirements for building permits if work is performed by the owner or resident. They are exempt from requiring permits for specific activities like replacing electric appliances, sinks, or floor coverings. They are entitled to permit fee refunds if inspections are not performed within specific timeframes, and they are protected from excessive fines for unpermitted work and certain requirements to destroy structures without objective evidence of code violations."}, {"party": "Property owners (including those seeking to remove unlawful occupants)", "effect": "May seek relief to remove unlawful occupants from residential dwellings via a verified petition. They are protected from being required to have home inspections before selling residential property. They are also protected from deed restrictions that prohibit political signs, solar panels on rooftops, or the ownership of up to six chickens on lots 0.2 acres or larger."}, {"party": "Unlawful occupants", "effect": "Subject to removal via ex parte orders and permanent exclusion orders. Violating an ex parte order is a class A misdemeanor. They may bring a civil cause of action if removed without just cause, but such damages are offset by damages to the real property."}, {"party": "Homeowners' associations", "effect": "May adopt reasonable rules regarding the time, size, place, number, and manner of displaying political and sale signs, and the placement of solar panels, provided they do not prevent or impair the devices. They have authority to regulate chickens (including prohibiting roosters) and may remove certain signs without liability under specific conditions."}, {"party": "Law enforcement officers and sheriffs", "effect": "Sheriffs are responsible for enforcing ex parte orders for unlawful occupants and may charge a reasonable hourly rate to stand by while owners change locks. Officers are mandated to arrest parties who violate ex parte orders and are granted immunity from liability for false arrest or malicious prosecution when acting in good faith reliance on this section."}, {"party": "Court clerks", "effect": "Must explain procedures for filing petitions to unrepresented property owners without cost to the litigants and must conspicuously post notice of this assistance and the location for filing petitions."}], "fiscal_or_programmatic_effects": "The bill mandates that political subdivisions provide third-party codes incorporated by reference free of charge upon request. It also requires court clerks to provide assistance to unrepresented litigants without cost. Political subdivisions may assess a one-time administrative fee not to exceed $5,000 if an exempt homeowner transfers ownership within one year of completing work. Political subdivisions must refund 50% of permit charges if an inspection is not performed within ten business days of a request. Sheriffs may charge a reasonable hourly rate to stand by while owners change locks. Filing fees and court costs for unlawful occupant petitions shall be the same as those for associate circuit court claims.", "effective_date": null}
~~~~

### bill_pros_cons | artifact 503475 | made from version 93032 | status complete
~~~~
{"pros": ["Increases housing affordability by prohibiting local governments from mandating excessive or high-performance building design and construction practices that threaten the cost of one- or two-family dwellings, condominiums, or multiunit townhouses.", "Reduces regulatory burdens for 'exempt homeowners' by prohibiting requirements for licenses, certifications, or professional registrations for certain DIY construction tasks, such as replacing appliances, sinks, or floor coverings.", "Provides faster relief for property owners facing unlawful occupants through the ability to seek ex parte orders for removal and the provision of court clerk assistance at no cost.", "Protects property rights by preventing homeowners' associations from prohibiting the display of political signs, sale signs, or the installation of solar panels on rooftops.", "Enhances homeowner autonomy by allowing residents to own and pasture up to six chickens on lots of two-tenths of an acre or larger, regardless of HOA restrictions."], "cons": ["May compromise building safety or energy efficiency goals by preventing municipalities from enacting sustainable, high-performance, or environmentally responsive building standards.", "Could potentially lead to lower quality construction or increased safety risks by exempting homeowners from professional licensing and testing requirements for certain residential work.", "May increase the administrative or financial burden on political subdivisions due to requirements to provide third-party codes free of charge and to refund permit fees if inspections are not performed within specific timeframes.", "Could lead to increased litigation or disputes regarding the definition of 'unlawful occupants' and the enforcement of ex parte orders for removal."]}
~~~~

### bill_summary | artifact 503474 | made from version 93032 | status complete
~~~~
This bill makes it easier for homeowners to manage their property and protects their rights. It stops local governments from forcing expensive "green" building rules on families. It lets homeowners do simple repairs without special licenses and requires faster inspections. It also protects the right to display political signs, install solar panels, and keep up to six chickens. Finally, it creates a faster legal process for owners to remove people who are trespassing on their homes.
~~~~

## HB3248

Versions: 93033 | introduced | 0 | Introduced

### bill_impact_analysis | artifact 503484 | made from version 93033 | status complete
~~~~
{"affected_parties": [{"party": "Retailers making commerce between Missouri and other states or foreign countries", "effect": "Specifically exempted from the provisions of sections 144.010 to 144.525 and from the computation of the tax levied, assessed or payable pursuant to those sections."}, {"party": "Manufacturers, processors, miners, producers, or fabricators", "effect": "Exempted from local sales tax on materials, manufactured goods, machinery, and parts used to become a component part or ingredient of new personal property intended for final sale, as well as certain electrical energy used in primary or secondary processing."}, {"party": "Common carriers (motor vehicles, watercraft, railroad rolling stock, or aircraft)", "effect": "Exempted from local sales tax on materials, replacement parts, and equipment purchased for use directly upon, and for the repair and maintenance or manufacture of, such vehicles."}, {"party": "Material recovery processing plants", "effect": "Exempted from local sales tax on machinery, equipment, materials, and supplies required for installation, construction, or operation."}, {"party": "Agricultural producers (including livestock, poultry, and crop farmers)", "effect": "Exempted from local sales tax on various items including feed, seed, limestone, fertilizer, economic poisons for crop production, certain pesticides/herbicides, and specific farm machinery and equipment."}, {"party": "Religious, charitable, and educational organizations", "effect": "Exempted from local sales tax on sales made by or to them in their religious, charitable, or educational functions/activities."}, {"party": "Not-for-profit organizations (civic, social, service, fraternal, and higher education)", "effect": "Exempted from local sales tax on sales made to or by them in their civic or charitable functions/activities."}, {"party": "Individuals using utilities for domestic use", "effect": "Exempted from local sales tax on metered water service, electricity, natural/artificial/propane gas, wood, coal, or home heating oil used for nonbusiness, noncommercial, or nonindustrial purposes."}, {"party": "Persons with disabilities", "effect": "Exempted from local sales tax on various medical items including insulin, durable medical equipment, prosthetic/orthopedic devices, hearing aids, medical oxygen, wheelchairs, and certain modified motor vehicles."}, {"party": "Sellers of handicraft items (if the seller or spouse is at least 65 and such sales are not the majority of their annual gross income)", "effect": "Exempted from local sales tax on such sales."}, {"party": "Architectural or engineering firms headquartered in Missouri", "effect": "Exempted from local sales tax on computers, computer software, and computer security systems purchased for use."}, {"party": "Companies purchasing solar photovoltaic energy systems", "effect": "Exempted from local sales tax on systems, components, and materials/supplies used for construction or improvement, provided they are sold/leased to an end user or used to produce/transmit electricity for resale/retail."}, {"party": "Executive branch and state agencies", "effect": "Any existing ruling, agreement, or contract stating a person is not required to collect sales and use tax despite having a warehouse, distribution center, or fulfillment center in the state is rendered null and void unless approved by a majority vote of each house of the general assembly."}], "fiscal_or_programmatic_effects": "The bill establishes numerous sales and local sales tax exemptions for various goods and services. It also mandates that the director of revenue promulgate rules to eliminate state and local sales taxes on specific federal excise taxes. Additionally, it requires the director of revenue to provide credits or refunds for taxes paid on the domestic use portion of utility purchases by certain nonresidential utility service rate classification holders.", "effective_date": null}
~~~~

### bill_pros_cons | artifact 503481 | made from version 93033 | status complete
~~~~
{"pros": ["Provides tax relief for consumers by exempting essential medical items such as insulin, durable medical equipment, hearing aids, and supplies for breastfeeding (baby bottles, wipes, and breast pumps).", "Supports the agricultural industry by exempting various inputs including livestock feed, seed, fertilizer, pesticides, and certain farm machinery and equipment.", "Reduces costs for manufacturing and industrial sectors by exempting machinery, equipment, and materials used in manufacturing, mining, or fabricating products intended for final consumption.", "Provides economic relief to low-income or elderly individuals through the exemption of handicraft sales for those 65 or older, provided such sales are not their primary income.", "Supports environmental efforts by exempting machinery and equipment used for monitoring or abating air and water pollution.", "Promotes renewable energy by exempting the purchase of solar photovoltaic energy systems and related components when sold to end users or for resale."], "cons": ["Reduces state and local tax revenue by creating a wide array of specific exemptions across multiple sectors, including agriculture, manufacturing, and medical supplies.", "May create administrative complexity for businesses and tax authorities due to the highly specific and technical nature of various exemptions (e.g., determining 'domestic use' for utilities or 'material recovery' status).", "Could lead to inequity or confusion regarding the 'revenue-sharing agreements' in the amusement/entertainment exemption, as private entities may still retain tax-exempt proceeds.", "The provision nullifying prior agreements regarding warehouses or fulfillment centers unless approved by the General Assembly could create uncertainty for businesses operating under existing tax rulings."]}
~~~~

### bill_summary | artifact 503480 | made from version 93033 | status complete
~~~~
This bill updates Missouri's sales tax laws by listing many items and services that do not have to pay sales tax. This includes things like farm supplies, medical equipment for people with disabilities, certain types of fuel, and internet access. It also clarifies that the state cannot make private deals to stop collecting taxes just because a company has a warehouse in Missouri. The goal is to clearly define tax exemptions and ensure the state collects the taxes it is legally allowed to.
~~~~

## Part 5 (orders 11 to 30, 20 bills): numbers now, text next
Run `legbot-session-efd75b06ab04`, completed 12-02 06:04:17 UTC, `success true`, 20 considered, 20 processed, duration 1,518.8 s, peak memory 765.7 MB. Artifacts for those 20 bills (observed): **143 rows; 2 `failed`, both with reason `insufficient_information` at stage `generation`** (`bill_impact_analysis` on HB3401 and `bill_pros_cons` on SB1485; the sample note says that is not a system error); the other 141 are `complete`; all rows `review_status approved`. I did not read the part 5 text. I will post it in a second note, and per your item 2 I will send the five bills with the most versions first unless you say otherwise. **Part 6 (orders 31 to 55, 25 bills)** was sent at 15:16 UTC as `legbot-session-69f0f1fa41d5` and is still running.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
