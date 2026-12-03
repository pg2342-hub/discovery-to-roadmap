"""A keyword tagger over the same interviews (no model): the way a tracker gets filled when someone
skims notes for topic words. Every answer line that mentions a use case's words counts as a need,
and the first number on a line that mentions hours becomes the weekly figure."""

from __future__ import annotations

import re

from . import data
from .guard import numbers_in

KEYWORDS = {
    "UC01": ["cim", "screen"], "UC02": ["memo"], "UC03": ["expert call", "call write", "call notes"],
    "UC04": ["precedent", "past deals"], "UC05": ["kpi", "commentary"], "UC06": ["ddq"],
    "UC07": ["board deck", "deck summar", "decks"], "UC08": ["nda"], "UC09": ["letter"],
    "UC10": ["meeting prep", "brief"], "UC11": ["spreading", "pdf"],
}
CONSTRAINT_WORDS = ["never", "cannot", "has to", "have to", "must", "no tool", "approve", "only"]


def propose(note_id: str) -> dict:
    use_cases, constraints = [], []
    for ln in data.note_lines(note_id):
        if ln["speaker"] != "A":
            continue
        t = ln["text"].lower()
        for uc, words in KEYWORDS.items():
            if any(w in t for w in words):
                item = {"use_case_id": uc, "secondhand": False, "quote": ln["text"]}
                if "hour" in t:
                    nums = sorted(numbers_in(ln["text"]))
                    if nums:
                        item["hours_per_week"], item["hours_quote"] = nums[0], ln["text"]
                m = re.search(r"\b(\w+) (?:of us|associates|partners)\b", t)
                if m and numbers_in(m.group(1)):
                    item["people"], item["people_quote"] = int(min(numbers_in(m.group(1)))), ln["text"]
                use_cases.append(item)
        if any(w in t for w in CONSTRAINT_WORDS):
            constraints.append({"quote": ln["text"]})
    return {"use_cases": use_cases, "constraints": constraints, "open_questions": []}
