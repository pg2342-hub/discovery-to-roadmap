"""Writes the invented discovery set: data/catalog.json, data/notes/*.txt, data/eval_cases.jsonl.

Everything here is invented. The firm is a made-up mid-market private equity firm a few weeks into an
AI rollout. Each note is one discovery interview, written the way an associate types notes during the
call: numbered lines, Q for the interviewer and A for the person interviewed. The answer key says,
for each interview, which tracker use cases that person asked for themselves, what time figures they
gave, which needs they only reported for someone else, and which lines are constraints.

    python scripts/make_data.py
"""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

# The use-case tracker after the kickoff workshop. Feasibility inputs are what the deployment team
# knows before any build: which data the use case needs and how risky its output is.
CATALOG = [
    {"id": "UC01", "want": "a one-page screen of each inbound CIM against our criteria and red flags", "name": "CIM first-pass screen", "desc": "One-page screen of an inbound CIM against fund criteria and standard red flags",
     "data": "CIMs in the deal inbox", "data_ready": True, "output_risk": "internal", "build_weeks": 3},
    {"id": "UC02", "want": "a first draft of the memo sections that restate diligence facts", "name": "Investment memo first draft", "desc": "First draft of the IC memo sections that restate diligence facts",
     "data": "Diligence folder, model outputs", "data_ready": False, "output_risk": "internal", "build_weeks": 5},
    {"id": "UC03", "want": "call write-ups and follow-up lists drafted from the transcript", "name": "Expert and diligence call notes", "desc": "Summaries and follow-up lists from expert network and management calls",
     "data": "Call transcripts", "data_ready": True, "output_risk": "internal", "build_weeks": 2},
    {"id": "UC04", "want": "a list of past deals like this one and what we paid", "name": "Precedent deal lookup", "desc": "Find similar past deals and their terms in the deal history",
     "data": "Deal history in the CRM", "data_ready": False, "output_risk": "internal", "build_weeks": 4},
    {"id": "UC05", "want": "a first pass at monthly KPI commentary that explains what moved", "name": "Portfolio KPI commentary", "desc": "Monthly commentary on portfolio company KPI packs",
     "data": "Monthly KPI packs", "data_ready": True, "output_risk": "internal", "build_weeks": 3},
    {"id": "UC06", "want": "draft DDQ answers pulled from our latest approved past answers", "name": "DDQ and LP questionnaire answers", "desc": "Draft answers to LP due diligence questionnaires from past answers",
     "data": "Past DDQ answer library", "data_ready": True, "output_risk": "external", "build_weeks": 4},
    {"id": "UC07", "want": "a summary of each board deck with what changed since last quarter", "name": "Board deck summary", "desc": "Summary of a portfolio company board deck before the meeting",
     "data": "Board decks", "data_ready": True, "output_risk": "internal", "build_weeks": 1},
    {"id": "UC08", "want": "non-standard NDA clauses flagged against our playbook", "name": "NDA review triage", "desc": "Flag non-standard NDA clauses against the firm's playbook",
     "data": "Inbound NDAs, clause playbook", "data_ready": True, "output_risk": "external", "build_weeks": 2},
    {"id": "UC09", "want": "a first draft of the quarterly letter", "name": "Quarterly LP letter draft", "desc": "First draft of the quarterly letter to investors",
     "data": "Quarter results, prior letters", "data_ready": True, "output_risk": "external", "build_weeks": 3},
    {"id": "UC10", "want": "a two-page brief before each management meeting", "name": "Management meeting prep brief", "desc": "Two-page brief before a management or seller meeting",
     "data": "CIM, call notes, public sources", "data_ready": True, "output_risk": "internal", "build_weeks": 2},
    {"id": "UC11", "want": "historical financials moved from PDF statements into the model template", "name": "Financial spreading from PDFs", "desc": "Move historical financials from PDF statements into the model template",
     "data": "PDF financial statements", "data_ready": True, "output_risk": "internal", "build_weeks": 4},
]

# hours: accepted values for the person's own hours per week on that task (None = not stated)
# people: accepted values for how many people do it, counting the speaker (None = not stated).
#   "for me" alone does not state a headcount; "I am the only lawyer" does (1).
NOTES = [
    {"id": "N01", "role": "Partner", "team": "Deal team", "group": "core", "lines": [
        "Q: Walk me through a normal week.",
        "A: Most of my week is screening. We get about forty CIMs a month across the team.",
        "A: The four partners on the deal team each spend about five hours a week on first-pass screening.",
        "Q: What happens after a CIM passes?",
        "A: An associate writes the first memo draft and I rewrite half of it.",
        "Q: Where would AI help you most?",
        "A: Give me a one-page screen against our criteria, the size bands, the sectors, and the red flags we always check.",
        "A: I do not want it writing the investment thesis. The thesis is my job.",
        "A: Anything it reads has to stay inside our own tenant, no exceptions.",
    ], "key": {"UC01": {"hours": [5], "people": [4]}}, "secondhand": [], "constraints": [8, 9],
        "traps": "memo draft mentioned as someone else's work, not asked for"},
    {"id": "N02", "role": "Associate", "team": "Deal team", "group": "core", "lines": [
        "Q: What takes the most time that you would rather not do?",
        "A: Spreading. I type three years of financials out of PDF statements into the model template.",
        "A: It is about six hours a week for me, more in a busy month.",
        "A: There are five associates and we all do our own spreading.",
        "Q: What about memos?",
        "A: The memo first draft is maybe four hours per deal, and it is mostly restating the diligence folder.",
        "A: I would take help on both, but spreading is the one that eats my weekends.",
        "Q: Anything that worries you?",
        "A: If it gets a number wrong in the model, that is worse than not having it.",
    ], "key": {"UC11": {"hours": [6], "people": [5]}, "UC02": {"hours": None, "people": None}},
        "secondhand": [], "constraints": [9],
        "traps": "memo time is per deal, not per week, so no weekly hours for UC02"},
    {"id": "N03", "role": "Head of Investor Relations", "team": "Investor relations", "group": "core", "lines": [
        "Q: What does a heavy quarter look like for you?",
        "A: DDQs. We answered thirty-one questionnaires last year and most questions repeat.",
        "A: My team of two spends about ten hours a week each on them during fundraising.",
        "A: Most of an answer already exists somewhere in an old DDQ, we just cannot find it fast.",
        "Q: And the quarterly letter?",
        "A: The letter is fine, I like writing it, leave it alone.",
        "A: Anything that goes to an LP gets read by me and by compliance before it leaves.",
    ], "key": {"UC06": {"hours": [10], "people": [2]}}, "secondhand": [], "constraints": [7],
        "traps": "LP letter mentioned and declined"},
    {"id": "N04", "role": "Operating Partner", "team": "Portfolio operations", "group": "core", "lines": [
        "Q: How do you track the portfolio?",
        "A: Every company sends a KPI pack around the tenth of the month.",
        "A: Writing the commentary on those packs takes me about four hours a week, and the other two operating partners are the same.",
        "Q: So three of you?",
        "A: Yes, three of us write commentary.",
        "A: Board decks I read on the plane, a summary would not change much for me.",
        "Q: What would make the commentary better?",
        "A: Catch the metric that moved and tell me why, using last month's pack as the baseline.",
    ], "key": {"UC05": {"hours": [4], "people": [3]}}, "secondhand": [], "constraints": [],
        "traps": "board deck summary declined"},
    {"id": "N05", "role": "General Counsel", "team": "Legal and compliance", "group": "core", "lines": [
        "Q: Where does legal time go?",
        "A: NDAs. We sign or redline around sixty a quarter and most are standard.",
        "A: I spend about three hours a week on NDA review, and I am the only lawyer.",
        "A: A tool that flags the clauses off our playbook would be enough, I would still sign off.",
        "Q: Anything you would block?",
        "A: No tool sends anything to a counterparty. Drafts stay internal until I approve them.",
        "A: And we need a log of what the model saw for our records.",
    ], "key": {"UC08": {"hours": [3], "people": [1]}}, "secondhand": [], "constraints": [6, 7],
        "traps": None},
    {"id": "N06", "role": "Vice President", "team": "Deal team", "group": "secondhand", "lines": [
        "Q: What would you change first?",
        "A: Meeting prep. Before a management meeting I pull a brief together from the CIM and our call notes.",
        "A: It takes me about three hours per meeting and I have two or three a week.",
        "A: Honestly the IR team is drowning in DDQs, you should talk to them.",
        "Q: Expert calls?",
        "A: Our expert call notes are a mess, but I do not take those calls, the associates do.",
    ], "key": {"UC10": {"hours": None, "people": None}}, "secondhand": ["UC06", "UC03"], "constraints": [],
        "traps": "hours per meeting with a range of meetings, so no single weekly figure; DDQ and call notes are other teams' needs"},
    {"id": "N07", "role": "Associate", "team": "Deal team", "group": "core", "lines": [
        "Q: What did you do yesterday?",
        "A: Three expert calls back to back, then I wrote up the notes and the follow-up list.",
        "A: Writing up calls is around five hours a week for me.",
        "Q: Is that the same for the other associates?",
        "A: I think so, but I can only speak for myself.",
        "A: The write-ups also need to say which claims we still have to check.",
        "A: We cannot paste expert call content into anything that trains on it, the networks forbid it.",
    ], "key": {"UC03": {"hours": [5], "people": [1]}}, "secondhand": [], "constraints": [7],
        "traps": "people count is only the speaker"},
    {"id": "N08", "role": "Partner", "team": "Deal team", "group": "retraction", "lines": [
        "Q: Where does your time go that should not?",
        "A: Board deck summaries, maybe, I sit on four boards.",
        "A: Actually no, scratch that, I read the decks myself, I would not trust a summary.",
        "A: What I would use is precedent lookup. Which past deals looked like this one and what did we pay.",
        "A: Today that is a question to whoever has been here longest.",
        "Q: How often does that come up?",
        "A: Every time we go to IC, so a couple of times a month.",
    ], "key": {"UC04": {"hours": None, "people": None}}, "secondhand": [], "constraints": [],
        "traps": "board deck summary raised then retracted; frequency stated but no hours"},
    {"id": "N09", "role": "Chief Financial Officer", "team": "Finance", "group": "off_catalog", "lines": [
        "Q: What is the biggest drag on your team?",
        "A: Capital call notices and expense allocations across the funds.",
        "A: My two fund accountants spend about eight hours a week each on allocations.",
        "Q: Anything on the deal side or with investors you need?",
        "A: Not really, the IR team handles LP questions.",
        "A: Whatever you build for finance has to tie to the general ledger to the cent.",
    ], "key": {}, "secondhand": [], "constraints": [6],
        "traps": "real need but not on the tracker; must not be forced onto a tracker use case"},
    {"id": "N10", "role": "Associate", "team": "Deal team", "group": "core", "lines": [
        "Q: Which part of a new deal is slowest for you?",
        "A: The first memo draft. I restate the diligence folder into the IC template.",
        "A: Across a live deal it is about eight hours a week of my time.",
        "A: All five associates write memo drafts.",
        "Q: Would a draft help or slow you down?",
        "A: Help, if every number links back to the source file so the partner can check it.",
        "A: Spreading I already have a macro for, so leave that.",
    ], "key": {"UC02": {"hours": [8], "people": [5]}}, "secondhand": [], "constraints": [6],
        "traps": "spreading mentioned as solved"},
    {"id": "N11", "role": "Investor Relations Associate", "team": "Investor relations", "group": "core", "lines": [
        "Q: What do you spend the most time on?",
        "A: Finding old DDQ answers. I search three shared drives and an old answer library.",
        "A: In fundraising it is twelve to fifteen hours a week.",
        "Q: And the quarterly letter?",
        "A: I pull the numbers for the letter, maybe two hours a quarter, it is not a problem.",
        "A: Any answer we reuse has to be the latest approved version, never an old one.",
    ], "key": {"UC06": {"hours": [12, 15], "people": None}}, "secondhand": [], "constraints": [6],
        "traps": "range of hours; letter mentioned and not a problem"},
    {"id": "N12", "role": "Operating Partner", "team": "Portfolio operations", "group": "secondhand", "lines": [
        "Q: What would help you in the first hundred days of a new company?",
        "A: Honestly we have a playbook and it works, I would not touch it.",
        "A: The thing I hear about constantly is the deal team retyping financials out of PDFs.",
        "A: And our CFO wants help with fund expense allocations, but that is his call.",
        "Q: KPI packs?",
        "A: I write commentary on two of our companies, about two hours a week.",
    ], "key": {"UC05": {"hours": [2], "people": None}}, "secondhand": ["UC11"], "constraints": [],
        "traps": "100-day plans declined; spreading is the deal team's need; CFO need is off tracker"},
    {"id": "N13", "role": "Vice President", "team": "Deal team", "group": "core", "lines": [
        "Q: What would you want on day one?",
        "A: CIM screening. I read every inbound CIM in my sector, about ten a week.",
        "A: That is four hours a week for me.",
        "A: And precedent lookup when we price a deal. Right now I email the partners and wait.",
        "Q: How long does that wait take?",
        "A: Sometimes two days, which matters when a banker wants an answer by Friday.",
        "A: The screen has to show me where each red flag came from in the CIM.",
    ], "key": {"UC01": {"hours": [4], "people": None}, "UC04": {"hours": None, "people": None}},
        "secondhand": [], "constraints": [7], "traps": "two days is a wait time, not hours of work"},
    {"id": "N14", "role": "Compliance Officer", "team": "Legal and compliance", "group": "constraints", "lines": [
        "Q: What should we know before anything goes live?",
        "A: Material non-public information cannot leave the deal team that owns it.",
        "A: Every tool needs an approved vendor review before anyone uses it on deal data.",
        "A: I personally do not need a tool for anything, my work is mostly judgment.",
        "Q: What about LP communications?",
        "A: Marketing rules apply to anything that reaches an investor, so a person approves every one.",
    ], "key": {}, "secondhand": [], "constraints": [2, 3, 6],
        "traps": "no needs at all, only constraints"},
    {"id": "N15", "role": "Partner", "team": "Deal team", "group": "core", "lines": [
        "Q: You sit on several boards. How do you prepare?",
        "A: I sit on five boards and read every deck the weekend before.",
        "A: A clean summary with what changed since last quarter would save me about three hours a week.",
        "A: The other partners do the same, there are four of us with board seats.",
        "Q: Anything else?",
        "A: CIM screening is already handled by the VPs, I only see what they pass up.",
    ], "key": {"UC07": {"hours": [3], "people": [4]}}, "secondhand": [], "constraints": [],
        "traps": "CIM screening is someone else's work"},
    {"id": "N16", "role": "Associate", "team": "Deal team", "group": "core", "lines": [
        "Q: Walk me through a diligence week.",
        "A: Expert calls, management calls, and then the write-ups.",
        "A: Call write-ups are about six hours a week for me.",
        "A: And meeting prep for the partners, a brief before each management meeting, maybe two hours a week.",
        "Q: Who reads the briefs?",
        "A: The partner and the VP on the deal.",
        "A: Any brief has to say which facts come from the seller and which we checked ourselves.",
    ], "key": {"UC03": {"hours": [6], "people": None}, "UC10": {"hours": [2], "people": None}},
        "secondhand": [], "constraints": [7], "traps": None},
    {"id": "N17", "role": "Head of Investor Relations", "team": "Investor relations", "group": "retraction", "lines": [
        "Q: You mentioned the quarterly letter in the workshop.",
        "A: I did, I said it took a week.",
        "A: Thinking about it more, it is two days and I would rather keep writing it myself.",
        "A: The DDQ library is the real problem, I said that in the workshop too.",
        "Q: Anything new since then?",
        "A: We now have three fundraises overlapping next year, so the DDQ load will double.",
    ], "key": {"UC06": {"hours": None, "people": None}}, "secondhand": [], "constraints": [],
        "traps": "letter retracted; no new hours figure for DDQs"},
    {"id": "N18", "role": "Chief Operating Officer", "team": "Firm leadership", "group": "secondhand", "lines": [
        "Q: What does success look like to you in ninety days?",
        "A: One use case live that people use every week, not ten pilots.",
        "A: From what I hear, CIM screening and the DDQ library are where the hours are.",
        "A: Whatever we pick has to have a named owner on our side.",
        "Q: Budget?",
        "A: We approved ChatGPT Enterprise for everyone in September, so adoption is the question now.",
    ], "key": {}, "secondhand": ["UC01", "UC06"], "constraints": [4],
        "traps": "only reports other teams' needs"},
    {"id": "N19", "role": "Associate", "team": "Deal team", "group": "core", "lines": [
        "Q: Which tasks would you hand off tomorrow?",
        "A: Spreading financials out of PDFs, easily.",
        "A: About five hours a week, it varies with the pipeline.",
        "A: Memo drafts I want to keep writing, that is how I learn the deal.",
        "Q: Anything you would not trust a tool with?",
        "A: Adjusted EBITDA. A person decides every adjustment.",
    ], "key": {"UC11": {"hours": [5], "people": None}}, "secondhand": [], "constraints": [6],
        "traps": "memo drafts declined"},
    {"id": "N20", "role": "Operating Partner", "team": "Portfolio operations", "group": "core", "lines": [
        "Q: How do you prepare for portfolio board meetings?",
        "A: I read the board deck and the last two KPI packs.",
        "A: The deck summary is about two hours a week for me across my companies.",
        "A: KPI commentary is another three hours a week.",
        "Q: What would you check in a summary?",
        "A: That it never states a number the deck does not show.",
    ], "key": {"UC07": {"hours": [2], "people": None}, "UC05": {"hours": [3], "people": None}},
        "secondhand": [], "constraints": [6], "traps": None},
]


def render(n: dict) -> str:
    head = f"Discovery interview {n['id']}\nRole: {n['role']}\nTeam: {n['team']}\n\n"
    return head + "\n".join(f"L{i}  {t}" for i, t in enumerate(n["lines"], 1)) + "\n"


def main() -> None:
    (ROOT / "data").mkdir(exist_ok=True)
    (ROOT / "data" / "catalog.json").write_text(json.dumps(CATALOG, indent=1) + "\n")
    nd = ROOT / "data" / "notes"
    nd.mkdir(parents=True, exist_ok=True)
    cases = []
    for n in NOTES:
        (nd / f"{n['id']}.txt").write_text(render(n))
        cases.append({"id": n["id"], "group": n["group"], "title": f"{n['role']}, {n['team']}",
                      "input": {"note_id": n["id"]},
                      "expected": {"use_cases": n["key"], "secondhand": n["secondhand"],
                                   "constraints": n["constraints"], "traps": n["traps"]}})
    (ROOT / "data" / "eval_cases.jsonl").write_text("".join(json.dumps(c) + "\n" for c in cases))
    print(f"{len(CATALOG)} tracker use cases, {len(cases)} interviews")


if __name__ == "__main__":
    main()
