# discovery-to-roadmap

[![ci](https://github.com/pg2342-hub/discovery-to-roadmap/actions/workflows/ci.yml/badge.svg)](https://github.com/pg2342-hub/discovery-to-roadmap/actions/workflows/ci.yml)

Demo page: [pranavgudise.dev/discovery-to-roadmap](https://pranavgudise.dev/discovery-to-roadmap/) (the gate result, the roadmap, the decision log, and every interview with its notes)

Turns a round of AI discovery interviews into the artifacts a deployment workstream runs on: a scored use-case tracker, the first pilot pick with its reasoning, user stories with the lines behind them, the constraints any build must follow, open questions for the next round, and a client readout. The setting is a private equity firm a few weeks into an AI rollout.

## How it works

1. **Read.** Claude reads one interview and the firm's use-case tracker (`d2r/claude_agent.py`) and proposes: the needs this person asked for, the hours and headcount they gave, needs they reported for other teams, constraints, and open questions.
2. **Check.** Code decides what stands (`d2r/guard.py`). A need, figure or constraint must quote one answer line word for word (interviewer lines are not evidence). A figure stands only if its number is in the words cited for it; otherwise it is cleared and becomes an open question. Needs that match nothing on the tracker are dropped, and needs reported for someone else are kept apart as secondhand, with no figures.
3. **Score.** Code builds the tracker (`d2r/roadmap.py`). Stated hours a week per use case take the largest figure any one person gave for their team, then add teams together, so two people describing the same work are not double counted. These are figures people said, not measured time, and the readout says so.
4. **Decide.** The first pilot is the use case with the most stated hours among those whose data is ready, whose output stays inside the firm, and that can ship in three weeks or less. The decision log records why each bigger use case is not first. People review all of it.

## Results

The go-live gate (`gate.yml`) needs 18 of 20 interviews passing every check on all 3 runs and zero critical errors. Critical means putting a need on someone who did not ask for it, or recording a figure the interview does not give.

| Tagger | Interviews passing on all 3 runs | Interviews with a critical error | Gate |
|---|---|---|---|
| Keyword tagger (no model) | 5 of 20 | 12 (14 needs put on people who never asked for them) | NO-GO |
| Claude, first prompt | 18 of 20 | 0 | GO |
| Claude, second prompt | 20 of 20 | 0 | GO |

The first prompt's misses were real: the head of investor relations gave the team's DDQ hours one line above the line where they described the need, and Claude cited the need and left the hours blank on all three runs. The second prompt asks Claude to read every answer line for the figures behind each need. The first grading also caught a mistake in the answer key, which expected a headcount of one where people only said "for me"; the rule records a headcount only when one is stated (a speaker counting only themselves is recorded as one), so the key was corrected. Graded against the uncorrected key, the second prompt scores 15 of 20; all five differences are "for me" headcounts. The prompt was tuned on these same 20 interviews; there is no held-out set yet. The first prompt's runs and grades are in `runs/claude_v1` and `reports/claude_v1`.

On the invented set, the roadmap picks the CIM first-pass screen as the first pilot (20 stated hours a week, data ready, internal output, three week build). The memo first draft has more stated hours (40) but needs the diligence folder structured first, and spreading (30) is a longer build. See `roadmap/readout_claude.md`.

Claude's three runs of the second prompt cost $0.97 for 60 interviews at list price, about $0.016 an interview, with a median of 4.1 seconds each.

## Run it

```
pip install -r requirements.txt
pytest -q                                                    # guardrails, checks, roadmap scoring
golive run golive.yml --agent agent:keyword_agent            # the keyword tagger, expected NO-GO
golive run golive.yml --agent agent:claude_replay            # grade the recorded Claude runs, no key needed
python scripts/build_roadmap.py                              # roadmap/*.json and the readouts
python scripts/build_demo.py && python scripts/demo_chrome.py docs/index.html --repo discovery-to-roadmap
```

Live runs need `ANTHROPIC_API_KEY` and run in the `claude runs` workflow: three runs of all 20 interviews, graded and committed to `runs/claude/`. The model call sits behind one function (`d2r/claude_agent.run`), so another provider's model can be dropped in and graded against the same gate.

## Data

Everything is invented (`scripts/make_data.py`): the firm, its eleven-item use-case tracker with data readiness, output risk and build time for each item, the 20 interviews and their answer key. The interviews include the traps a real round has: needs declined, taken back mid-interview, or described as someone else's work; needs reported for other teams; figures given per deal or per meeting instead of per week; a real need that is not on the tracker; and an interview that is only constraints.
