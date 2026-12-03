# Discovery readout

Figures are what people said in interviews, not measured time. Measured numbers come from the pilot.

## Use-case tracker

| Use case | Interviews | Secondhand | Stated hours a week | Data | Status |
|---|---|---|---|---|---|
| UC02 Investment memo first draft | 2 | 0 | 40 | not ready | Needs data work first |
| UC11 Financial spreading from PDFs | 2 | 1 | 30 | ready | Phase 2: longer build |
| UC06 DDQ and LP questionnaire answers | 3 | 2 | 20 | ready | Needs a review step before anything leaves |
| UC01 CIM first-pass screen | 2 | 1 | 20 | ready | First pilot |
| UC07 Board deck summary | 2 | 0 | 14 | ready | Pilot candidate |
| UC05 Portfolio KPI commentary | 3 | 0 | 12 | ready | Pilot candidate |
| UC03 Expert and diligence call notes | 2 | 1 | 6 | ready | Pilot candidate |
| UC08 NDA review triage | 1 | 0 | 3 | ready | Needs a review step before anything leaves |
| UC10 Management meeting prep brief | 2 | 0 | 2 | ready | Pilot candidate |
| UC04 Precedent deal lookup | 2 | 0 | not stated | not ready | Needs data work first |
| UC09 Quarterly LP letter draft | 0 | 0 | not stated | ready | Not asked for |

## Decision log

- **D1. First pilot: UC01 CIM first-pass screen.** 20 stated hours a week across 1 team, data is ready, output stays inside the firm, 3 week build. (N01 L7, N13 L2)
- **D2. Not first: UC02 Investment memo first draft.** More stated hours (40 a week), but: needs data work first. (N02 L6, N10 L2)
- **D3. Not first: UC11 Financial spreading from PDFs.** More stated hours (30 a week), but: phase 2: longer build. (N02 L2, N19 L2)
- **D4. Not first: UC06 DDQ and LP questionnaire answers.** As many stated hours (20 a week), but: needs a review step before anything leaves. (N03 L4, N11 L2, N17 L4)

## User stories for the top use cases

- **UC01 CIM first-pass screen.** As a partner, I want a one-page screen of each inbound CIM against our criteria and red flags. Users: Partner, Vice President. Needs: CIMs in the deal inbox.
  - N01 L7: "Give me a one-page screen against our criteria, the size bands, the sectors, and the red flags we always check."
  - N13 L2: "CIM screening. I read every inbound CIM in my sector, about ten a week."
- **UC02 Investment memo first draft.** As an associate, I want a first draft of the memo sections that restate diligence facts. Users: Associate. Needs: Diligence folder, model outputs.
  - N02 L6: "The memo first draft is maybe four hours per deal, and it is mostly restating the diligence folder."
  - N10 L2: "The first memo draft. I restate the diligence folder into the IC template."
- **UC11 Financial spreading from PDFs.** As an associate, I want historical financials moved from PDF statements into the model template. Users: Associate. Needs: PDF financial statements.
  - N02 L2: "Spreading. I type three years of financials out of PDF statements into the model template."
  - N19 L2: "Spreading financials out of PDFs, easily."

## Constraints any build must follow

- Partner (N01 L9): "Anything it reads has to stay inside our own tenant, no exceptions."
- Partner (N01 L8): "I do not want it writing the investment thesis. The thesis is my job."
- Associate (N02 L9): "If it gets a number wrong in the model, that is worse than not having it."
- Head of Investor Relations (N03 L7): "Anything that goes to an LP gets read by me and by compliance before it leaves."
- General Counsel (N05 L6): "No tool sends anything to a counterparty. Drafts stay internal until I approve them."
- General Counsel (N05 L7): "And we need a log of what the model saw for our records."
- Associate (N07 L7): "We cannot paste expert call content into anything that trains on it, the networks forbid it."
- Chief Financial Officer (N09 L6): "Whatever you build for finance has to tie to the general ledger to the cent."
- Associate (N10 L6): "Help, if every number links back to the source file so the partner can check it."
- Investor Relations Associate (N11 L6): "Any answer we reuse has to be the latest approved version, never an old one."
- Vice President (N13 L7): "The screen has to show me where each red flag came from in the CIM."
- Compliance Officer (N14 L2): "Material non-public information cannot leave the deal team that owns it."
- Compliance Officer (N14 L3): "Every tool needs an approved vendor review before anyone uses it on deal data."
- Compliance Officer (N14 L6): "Marketing rules apply to anything that reaches an investor, so a person approves every one."
- Associate (N16 L7): "Any brief has to say which facts come from the seller and which we checked ourselves."
- Chief Operating Officer (N18 L4): "Whatever we pick has to have a named owner on our side."
- Associate (N19 L6): "Adjusted EBITDA. A person decides every adjustment."
- Operating Partner (N20 L6): "That it never states a number the deck does not show."

## Open questions

- Partner (N01): Memo drafting (possible UC02): an associate writes the first memo draft and the partner rewrites half of it, but the partner did not ask for help here. Confirm with associates whether they want help with the restated-facts sections, keeping the thesis out of scope.
- Associate (N02): UC02: The associate gave about four hours per deal for the memo first draft. How many deals a week or month do they work on, so this can be turned into hours per week?
- Associate (N02): UC02: Do all five associates write memo first drafts, or only some of them?
- Associate (N02): UC11: How will spread figures be checked against the source PDFs before they go into the model? The associate said one wrong number is worse than having no tool.
- Head of Investor Relations (N03): DDQ time (ten hours a week each) is only during fundraising. How many weeks a year does fundraising run, and how much DDQ work is there outside it?
- Head of Investor Relations (N03): Where are past DDQ answers kept now (format, location, access rights), and could a tool search them?
- Vice President (N06): UC10 meeting prep: the VP gave about three hours per meeting and two or three meetings a week. That is time per meeting, so it is not logged as hours per week. Confirm a weekly figure with them directly.
- Vice President (N06): UC10: how many people on the deal team prepare management meeting briefs? No headcount was given.
- Vice President (N06): UC06: follow up with the IR team to confirm the DDQ workload and get their own figures.
- Vice President (N06): UC03: follow up with the associates who take expert calls to confirm the need and get their figures.
- Associate (N07): Do the other associates also spend about five hours a week writing up calls? N07 thinks so but could only speak for themselves.
- Associate (N07): UC03 requirement: the write-ups need to say which claims still have to be checked.
- Partner (N08): UC04: How much time does each precedent lookup take? The partner said it comes up 'a couple of times a month' (every IC) but gave no hours.
- Partner (N08): UC04: Who else on the deal team does precedent lookups? The partner did not give a headcount.
- Partner (N08): UC04: Where is the deal history and the record of past deal terms kept today? Right now the answer comes from 'whoever has been here longest'.
- Chief Financial Officer (N09): Capital call notices and expense allocations across the funds (L2) don't match any tracker use case. Should a new use case be added? L3 says the CFO's two fund accountants spend about eight hours a week each on allocations. That is their time, not the CFO's, so it should be confirmed with them.
- Chief Financial Officer (N09): Asked about deal-side or investor needs, the CFO said 'Not really' and that the IR team handles LP questions (L5). The CFO doesn't need UC06 or UC09. Should the team ask IR directly whether they need help?
- Investor Relations Associate (N11): The 12-15 hours a week on DDQ answers applies during fundraising. How much time goes to DDQ work outside fundraising periods?
- Investor Relations Associate (N11): How many people on the investor relations team search for and reuse DDQ answers?
- Operating Partner (N12): The CFO reportedly wants help with fund expense allocations (L4: "our CFO wants help with fund expense allocations, but that is his call"). This is secondhand and matches no tracker use case. Confirm the need with the CFO and decide whether to add a new use case.
- Operating Partner (N12): Confirm the PDF financial spreading need (UC11) directly with the deal team, including their hours per week and how many people do it.
- Operating Partner (N12): For KPI commentary (UC05): is the Operating Partner the only person writing it, or do others in portfolio operations cover other companies? Headcount was not stated.
- Vice President (N13): UC04 precedent lookup: how much of the VP's own time per week goes into it? The interview only gives a wait of up to two days for partner replies.
- Vice President (N13): UC01 and UC04: how many people on the deal team do CIM screening and precedent lookups? No headcount was given.
- Associate (N16): How many people on the deal team write call notes and meeting briefs? The interview didn't give a headcount for either task.
- Head of Investor Relations (N17): UC06 DDQ answers: how many hours per week does the speaker spend on DDQs now, and how many people on the IR team work on them? With three fundraises overlapping next year, the speaker expects the DDQ load to double.
- Head of Investor Relations (N17): UC09 quarterly LP letter: the speaker declined help. They will keep writing it themselves and now put it at two days, not the week they said in the workshop. Should UC09 be dropped for IR?
- Chief Operating Officer (N18): CIM screening (UC01) and the DDQ library (UC06) were reported secondhand. We need to confirm hours and headcount with the deal team and the IR/DDQ team.
- Chief Operating Officer (N18): Which single use case should go live within 90 days, and who is the named owner on the firm's side?
- Chief Operating Officer (N18): ChatGPT Enterprise was approved for everyone in September. Should builds run on that platform, and how will weekly adoption be measured?
