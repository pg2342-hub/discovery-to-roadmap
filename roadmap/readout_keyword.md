# Discovery readout

Figures are what people said in interviews, not measured time. Measured numbers come from the pilot.

## Use-case tracker

| Use case | Interviews | Secondhand | Stated hours a week | Data | Status |
|---|---|---|---|---|---|
| UC01 CIM first-pass screen | 5 | 0 | 16 | ready | Pilot candidate |
| UC03 Expert and diligence call notes | 3 | 0 | 6 | ready | Pilot candidate |
| UC05 Portfolio KPI commentary | 3 | 0 | 6 | ready | Pilot candidate |
| UC02 Investment memo first draft | 4 | 0 | 4 | not ready | Needs data work first |
| UC08 NDA review triage | 1 | 0 | 3 | ready | Needs a review step before anything leaves |
| UC07 Board deck summary | 3 | 0 | 2 | ready | Pilot candidate |
| UC09 Quarterly LP letter draft | 2 | 0 | 2 | ready | Needs a review step before anything leaves |
| UC10 Management meeting prep brief | 2 | 0 | 2 | ready | Pilot candidate |
| UC06 DDQ and LP questionnaire answers | 5 | 0 | not stated | ready | Needs a review step before anything leaves |
| UC11 Financial spreading from PDFs | 4 | 0 | not stated | ready | Phase 2: longer build |
| UC04 Precedent deal lookup | 2 | 0 | not stated | not ready | Needs data work first |

## Decision log

- **D1. First pilot: UC01 CIM first-pass screen.** 16 stated hours a week across 1 team(s), data is ready, output stays inside the firm, 3 week build. (N01 L2, N06 L2, N13 L2, N15 L6, N18 L3)

## User stories for the top use cases

- **UC01 CIM first-pass screen.** As a chief operating officer, I want a one-page screen of an inbound CIM against fund criteria and standard red flags. Users: Chief Operating Officer, Partner, Vice President. Needs: CIMs in the deal inbox.
  - N01 L2: "Most of my week is screening. We get about forty CIMs a month across the team."
  - N06 L2: "Meeting prep. Before a management meeting I pull a brief together from the CIM and our call notes."
  - N13 L2: "CIM screening. I read every inbound CIM in my sector, about ten a week."
  - N15 L6: "CIM screening is already handled by the VPs, I only see what they pass up."
  - N18 L3: "From what I hear, CIM screening and the DDQ library are where the hours are."
- **UC03 Expert and diligence call notes.** As a associate, I want a summaries and follow-up lists from expert network and management calls. Users: Associate, Vice President. Needs: Call transcripts.
  - N06 L2: "Meeting prep. Before a management meeting I pull a brief together from the CIM and our call notes."
  - N07 L2: "Three expert calls back to back, then I wrote up the notes and the follow-up list."
  - N16 L2: "Expert calls, management calls, and then the write-ups."
- **UC05 Portfolio KPI commentary.** As a operating partner, I want a monthly commentary on portfolio company KPI packs. Users: Operating Partner. Needs: Monthly KPI packs.
  - N04 L2: "Every company sends a KPI pack around the tenth of the month."
  - N12 L6: "I write commentary on two of our companies, about two hours a week."
  - N20 L2: "I read the board deck and the last two KPI packs."

## Constraints any build must follow

- Partner (N01 L9): "Anything it reads has to stay inside our own tenant, no exceptions."
- Head of Investor Relations (N03 L4): "Most of an answer already exists somewhere in an old DDQ, we just cannot find it fast."
- General Counsel (N05 L3): "I spend about three hours a week on NDA review, and I am the only lawyer."
- General Counsel (N05 L6): "No tool sends anything to a counterparty. Drafts stay internal until I approve them."
- Associate (N07 L5): "I think so, but I can only speak for myself."
- Associate (N07 L6): "The write-ups also need to say which claims we still have to check."
- Associate (N07 L7): "We cannot paste expert call content into anything that trains on it, the networks forbid it."
- Chief Financial Officer (N09 L6): "Whatever you build for finance has to tie to the general ledger to the cent."
- Investor Relations Associate (N11 L6): "Any answer we reuse has to be the latest approved version, never an old one."
- Vice President (N13 L7): "The screen has to show me where each red flag came from in the CIM."
- Compliance Officer (N14 L2): "Material non-public information cannot leave the deal team that owns it."
- Compliance Officer (N14 L3): "Every tool needs an approved vendor review before anyone uses it on deal data."
- Compliance Officer (N14 L6): "Marketing rules apply to anything that reaches an investor, so a person approves every one."
- Partner (N15 L6): "CIM screening is already handled by the VPs, I only see what they pass up."
- Associate (N16 L7): "Any brief has to say which facts come from the seller and which we checked ourselves."
- Chief Operating Officer (N18 L4): "Whatever we pick has to have a named owner on our side."
- Chief Operating Officer (N18 L6): "We approved ChatGPT Enterprise for everyone in September, so adoption is the question now."
- Operating Partner (N20 L6): "That it never states a number the deck does not show."

## Open questions

- None
