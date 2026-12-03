"""The judgment step: Claude reads one discovery interview and proposes which tracker use cases the
person asked for, the figures they gave, needs they reported for others, and constraints.
Code checks every item against the interview (d2r/guard.py) and does all scoring (d2r/roadmap.py),
so the model never sets a score or a ranking."""

from __future__ import annotations

import json
import os
import time

from . import data

MODEL = os.environ.get("D2R_MODEL", "claude-opus-5-5")
PRICE_IN, PRICE_OUT = 4.0 / 1e6, 20.0 / 1e6  # USD per token, list price

SYSTEM = """You support an AI deployment team that is a few weeks into a rollout at a private equity firm.
You read one discovery interview at a time and update the team's use-case tracker. Each line of the
interview is numbered. Q lines are the interviewer; A lines are the person interviewed.

Rules:
1. A use case counts for this person only if they ask for help with work THEY do. Something they decline,
   take back later in the interview, say is already solved, or describe as someone else's work is not a
   need for them.
2. A need they report on behalf of another person or team goes in use_cases with secondhand: true and no
   figures. The team will confirm it with those people.
3. Map each need to one tracker use case by id. If a need fits none of them, do not force it: write it as
   an open question instead.
4. Figures often sit on a different line from the need, or come up later in the interview. Read every
   A line for the hours and headcount behind each need before you submit.
   hours_per_week is the speaker's own time on that task, only when they state it as time per week. Time
   per deal, per meeting or per quarter, or a wait time, is not hours per week: leave it null. If they give
   a range, use the low end.
5. people is how many people do that task, counting the speaker, only when the interview says so, for
   example "my team of two" or "I am the only lawyer". If the speaker says they can only speak for
   themselves, people is 1.
6. Constraints are rules any build must follow (data handling, approvals, what a tool may never do).
7. Every quote must be copied exactly, character for character, from ONE A line. hours_quote and
   people_quote are the exact words that state each figure.
Call submit_discovery once."""

SUBMIT = {
    "name": "submit_discovery",
    "description": "Submit what this interview adds to the use-case tracker.",
    "input_schema": {
        "type": "object",
        "properties": {
            "use_cases": {"type": "array", "items": {"type": "object", "properties": {
                "use_case_id": {"type": "string"},
                "secondhand": {"type": "boolean"},
                "quote": {"type": "string", "description": "Exact words from one A line showing the need"},
                "hours_per_week": {"type": ["number", "null"]},
                "hours_quote": {"type": ["string", "null"]},
                "people": {"type": ["integer", "null"]},
                "people_quote": {"type": ["string", "null"]}},
                "required": ["use_case_id", "secondhand", "quote"]}},
            "constraints": {"type": "array", "items": {"type": "object", "properties": {
                "quote": {"type": "string"}}, "required": ["quote"]}},
            "open_questions": {"type": "array", "items": {"type": "string"}},
        },
        "required": ["use_cases", "constraints", "open_questions"],
    },
}


def _tracker() -> str:
    return "\n".join(f"{u['id']}  {u['name']}: {u['desc']}" for u in data.catalog())


def run(note_id: str, client=None) -> dict:
    import anthropic

    client = client or anthropic.Anthropic()
    prompt = f"Use-case tracker:\n{_tracker()}\n\nInterview:\n{data.note_text(note_id)}"
    t0 = time.time()
    messages = [{"role": "user", "content": prompt}]
    usage = {"input_tokens": 0, "output_tokens": 0}
    proposal = None
    for _ in range(3):
        msg = client.messages.create(model=MODEL, max_tokens=8000, system=SYSTEM, tools=[SUBMIT], messages=messages)
        usage["input_tokens"] += msg.usage.input_tokens
        usage["output_tokens"] += msg.usage.output_tokens
        proposal = next((b.input for b in msg.content if b.type == "tool_use"), None)
        if proposal is not None:
            break
        messages += [{"role": "assistant", "content": msg.content},
                     {"role": "user", "content": "Call submit_discovery with your answer."}]
    usage |= {"seconds": round(time.time() - t0, 1), "model": MODEL}
    usage["cost_usd"] = round(usage["input_tokens"] * PRICE_IN + usage["output_tokens"] * PRICE_OUT, 5)
    return {"note_id": note_id, "proposal": proposal or {"use_cases": [], "constraints": [], "open_questions": []},
            "usage": usage}


if __name__ == "__main__":
    import sys

    print(json.dumps(run(sys.argv[1]), indent=1))
