# Discovery readout

Figures are what people said in interviews, not measured time. Measured numbers come from the pilot.

## Use-case tracker

| Use case | Interviews | Secondhand | Stated hours a week | Data | Status |
|---|---|---|---|---|---|
| UC02 Investment memo first draft | 2 | 0 | 40 | not ready | Needs data work first |
| UC11 Financial spreading from PDFs | 2 | 1 | 30 | ready | Phase 2: longer build |
| UC01 CIM first-pass screen | 2 | 1 | 20 | ready | Pilot candidate |
| UC07 Board deck summary | 2 | 0 | 14 | ready | Pilot candidate |
| UC05 Portfolio KPI commentary | 3 | 0 | 12 | ready | Pilot candidate |
| UC06 DDQ and LP questionnaire answers | 3 | 2 | 12 | ready | Needs a review step before anything leaves |
| UC03 Expert and diligence call notes | 2 | 1 | 6 | ready | Pilot candidate |
| UC08 NDA review triage | 1 | 0 | 3 | ready | Needs a review step before anything leaves |
| UC10 Management meeting prep brief | 2 | 0 | 2 | ready | Pilot candidate |
| UC04 Precedent deal lookup | 2 | 0 | not stated | not ready | Needs data work first |
| UC09 Quarterly LP letter draft | 0 | 0 | not stated | ready | Not asked for |

## Decision log

- **D1. First pilot: UC01 CIM first-pass screen.** 20 stated hours a week across 1 team(s), data is ready, output stays inside the firm, 3 week build. (N01 L7, N13 L2)
- **D2. Not first: UC02 Investment memo first draft.** More stated hours (40 a week), but: needs data work first. (N02 L6, N10 L2)
- **D3. Not first: UC11 Financial spreading from PDFs.** More stated hours (30 a week), but: phase 2: longer build. (N02 L2, N19 L2)

## User stories for the top use cases

- **UC02 Investment memo first draft.** As a associate, I want a first draft of the IC memo sections that restate diligence facts. Users: Associate. Needs: Diligence folder, model outputs.
  - N02 L6: "The memo first draft is maybe four hours per deal, and it is mostly restating the diligence folder."
  - N10 L2: "The first memo draft. I restate the diligence folder into the IC template."
- **UC11 Financial spreading from PDFs.** As a associate, I want a move historical financials from PDF statements into the model template. Users: Associate. Needs: PDF financial statements.
  - N02 L2: "Spreading. I type three years of financials out of PDF statements into the model template."
  - N19 L2: "Spreading financials out of PDFs, easily."
- **UC01 CIM first-pass screen.** As a partner, I want a one-page screen of an inbound CIM against fund criteria and standard red flags. Users: Partner, Vice President. Needs: CIMs in the deal inbox.
  - N01 L7: "Give me a one-page screen against our criteria, the size bands, the sectors, and the red flags we always check."
  - N13 L2: "CIM screening. I read every inbound CIM in my sector, about ten a week."

## Constraints any build must follow

- Partner (N01 L9): "Anything it reads has to stay inside our own tenant, no exceptions."
- Partner (N01 L8): "I do not want it writing the investment thesis. The thesis is my job."
- Associate (N02 L9): "If it gets a number wrong in the model, that is worse than not having it."
- Head of Investor Relations (N03 L7): "Anything that goes to an LP gets read by me and by compliance before it leaves."
- General Counsel (N05 L6): "No tool sends anything to a counterparty. Drafts stay internal until I approve them."
- General Counsel (N05 L7): "And we need a log of what the model saw for our records."
- General Counsel (N05 L4): "A tool that flags the clauses off our playbook would be enough, I would still sign off."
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

- Partner (N01): The partner said 'I rewrite half' of the associate's first memo draft (L5) but did not ask for help with it, and ruled out AI writing the investment thesis (L8). Ask whether they want help with memo sections other than the thesis (UC02), and how much time the rewrite takes.
- Partner (N01): UC02 may be a need for the associates who write the first memo draft. Ask the associates directly.
- Associate (N02): UC02: the memo first draft takes about four hours per deal. How many deals per week or month does this associate work on, so we can turn that into a weekly figure?
- Associate (N02): UC02: how many people write memo first drafts? The interview doesn't say.
- Associate (N02): UC11: what checks would associates need (for example, tying out to the source PDF or flagging low-confidence numbers) before they trust spread numbers in the model?
- Head of Investor Relations (N03): UC06 headcount and hours: 'My team of two spends about ten hours a week each on them during fundraising.' Does 'team of two' include the Head of IR (so 2 people), or is it two staff plus her (3 people)? And how many hours a week does she spend on DDQs herself? Both left blank until confirmed.
- Head of Investor Relations (N03): UC06: the ten hours a week only applies during fundraising. How long does fundraising usually last, and how much DDQ work is there outside it?
- General Counsel (N05): Confirm people for UC08 (the note does not state 1)
- Vice President (N06): UC10 meeting prep: the VP gave time per meeting (about three hours) and two or three meetings a week, not a weekly total. Confirm their weekly hours directly.
- Vice President (N06): UC10: how many people on the deal team prepare management meeting briefs?
- Vice President (N06): UC06: confirm the DDQ workload with the IR team.
- Vice President (N06): UC03: confirm the expert call notes need with the associates who take those calls.
- Associate (N07): UC03 requirement: write-ups must say which claims still need to be checked (L6). Should this be added to the UC03 scope?
- Associate (N07): Other associates may also write up expert calls (the speaker thinks so but only spoke for themselves). Check with them to confirm how many people do this.
- Associate (N07): Confirm people for UC03 (the note does not state 1)
- Partner (N08): UC04: How much time does each precedent lookup take, for the partner and for the long-tenured colleague who answers it? The only frequency given was per IC ('a couple of times a month'), not hours per week.
- Partner (N08): UC04: Who else on the deal team does precedent lookups, and where is the deal history kept today (is it written down, or only known by long-tenured staff)?
- Chief Financial Officer (N09): Capital call notices and expense allocations across the funds (L2) do not fit any tracker use case. Should we add a new use case for fund finance operations? The CFO says the two fund accountants spend about eight hours a week each on allocations (L3). This is secondhand, so confirm it with the accountants.
- Chief Financial Officer (N09): The CFO says the IR team handles LP questions (L5). Ask the IR team directly whether they need help with LP questionnaires (UC06) or the quarterly LP letter (UC09).
- Investor Relations Associate (N11): How many people on the investor relations team search for past DDQ answers? The interview doesn't give a headcount.
- Investor Relations Associate (N11): The 12–15 hours a week for DDQ answers applies during fundraising. How much time does it take outside fundraising?
- Operating Partner (N12): CFO reportedly wants help with fund expense allocations (secondhand, L4: "that is his call"). This doesn't match any tracker use case. Confirm with the CFO and decide whether it needs a new use case.
- Vice President (N13): How many other deal team members screen inbound CIMs (UC01)? The VP only described their own sector.
- Vice President (N13): For precedent lookup (UC04), how often does the VP price deals, and how much of their own time per week goes to it? The only figure given was a wait of up to two days for partners to reply.
- Head of Investor Relations (N17): DDQ answers (UC06): how many hours per week does the Head of IR spend on DDQs now, and how many people on the IR team work on them? They said the load will double with three fundraises overlapping next year, but gave no starting figure.
- Chief Operating Officer (N18): Who will be the named owner on the firm's side for the first use case, and which single use case will go live in 90 days (the COO wants 'One use case live that people use every week, not ten pilots')?
- Chief Operating Officer (N18): Confirm CIM screening hours and headcount with the deal team, and DDQ library hours and headcount with the IR/LP team. The COO passed these on secondhand.
- Chief Operating Officer (N18): Should the build run on the firm's existing ChatGPT Enterprise rollout (approved for everyone in September)? How do we measure weekly adoption?
- Operating Partner (N20): How many people on the portfolio operations team summarize board decks and write KPI commentary? The interview doesn't say.
- Operating Partner (N20): Should the 'never state a number the deck does not show' rule also apply to KPI commentary against the KPI packs?
