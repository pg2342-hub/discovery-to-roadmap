"""Code decides what stands from a proposed extraction. The model proposes; this file checks.

- Every use case, constraint and figure must cite words that appear in ONE answer line of the
  interview (interviewer questions are not evidence). Anything that does not trace is dropped.
- Use cases must be on the tracker. Anything else becomes an open question.
- A figure (hours a week, people) stands only if the number itself appears in the words cited for
  it. Otherwise it is cleared and an open question asks the interviewee to confirm it.
- Needs reported for someone else are kept apart as secondhand and carry no figures.
"""

from __future__ import annotations

import re

from . import data

WORDS = {"one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7, "eight": 8,
         "nine": 9, "ten": 10, "eleven": 11, "twelve": 12, "thirteen": 13, "fourteen": 14,
         "fifteen": 15, "sixteen": 16, "eighteen": 18, "twenty": 20, "thirty": 30, "forty": 40}


def _norm(s: str) -> str:
    return re.sub(r"\s+", " ", (s or "").replace("’", "'")).strip().casefold()


def numbers_in(text: str) -> set[float]:
    t = _norm(text)
    found = {float(x) for x in re.findall(r"\d+(?:\.\d+)?", t)}
    found |= {float(v) for w, v in WORDS.items() if re.search(rf"\b{w}\b", t)}
    return found


def locate(note_id: str, quote: str) -> int | None:
    """Line number of the answer line that contains the quote, or None."""
    q = _norm(quote).strip(" .\"'")
    if len(q) < 8:
        return None
    for ln in data.note_lines(note_id):
        if ln["speaker"] == "A" and q in _norm(ln["text"]):
            return ln["n"]
    return None


def finalize(proposal: dict, note_id: str) -> dict:
    ids = data.catalog_ids()
    problems, dropped, questions = [], [], list(proposal.get("open_questions") or [])
    firsthand: dict[str, dict] = {}
    secondhand: dict[str, dict] = {}

    for item in proposal.get("use_cases") or []:
        uc = (item.get("use_case_id") or "").strip().upper()
        line = locate(note_id, item.get("quote", ""))
        if uc not in ids:
            dropped.append({"item": item, "why": "not on the tracker"})
            problems.append(f"{uc or '?'} is not a tracker use case")
            continue
        if line is None:
            dropped.append({"item": item, "why": "quote not found in an answer line"})
            problems.append(f"{uc} quote does not trace to the interview")
            continue
        if item.get("secondhand"):
            secondhand.setdefault(uc, {"use_case_id": uc, "line": line, "quote": item["quote"]})
            continue
        rec = {"use_case_id": uc, "line": line, "quote": item["quote"], "hours_per_week": None,
               "people": None, "hours_line": None, "people_line": None}
        for field, qfield, lfield in (("hours_per_week", "hours_quote", "hours_line"),
                                      ("people", "people_quote", "people_line")):
            val = item.get(field)
            if val in (None, "", 0):
                continue
            q = item.get(qfield) or item.get("quote", "")
            qline = locate(note_id, q)
            speaker_only = field == "people" and float(val) == 1  # the speaker alone needs no number in the words
            if qline is None or (not speaker_only and float(val) not in numbers_in(q)):
                problems.append(f"{uc} {field}={val} is not in the words cited for it")
                questions.append(f"Confirm {field.replace('_', ' ')} for {uc} (the note does not state {val})")
                continue
            rec[field], rec[lfield] = float(val), qline
        prev = firsthand.get(uc)
        if prev is None:
            firsthand[uc] = rec
        else:  # same need cited twice: keep any figure either citation carries
            for f in ("hours_per_week", "people", "hours_line", "people_line"):
                if prev[f] is None and rec[f] is not None:
                    prev[f] = rec[f]

    for uc in list(secondhand):
        if uc in firsthand:
            del secondhand[uc]

    constraints = []
    for c in proposal.get("constraints") or []:
        line = locate(note_id, c.get("quote", ""))
        if line is None:
            dropped.append({"item": c, "why": "constraint quote not found"})
            problems.append("a constraint quote does not trace to the interview")
            continue
        if line not in {x["line"] for x in constraints}:
            constraints.append({"line": line, "quote": c["quote"]})

    return {"note_id": note_id, "use_cases": list(firsthand.values()), "secondhand": list(secondhand.values()),
            "constraints": constraints, "open_questions": questions,
            "guard": {"ok": not problems, "problems": problems, "dropped": dropped}}
