"""Turns checked tracker updates (one per interview) into the roadmap a workstream owner reviews:
a scored use-case tracker, the first pilot pick with its reasoning, requirements and user stories for
the top use cases, the constraints, the open questions and a decision log. All scoring is code.

Scoring, in plain terms:
- Stated hours a week for a use case = for each team, the largest figure anyone on that team gave
  (hours a week times the people doing it, when both were said). Teams are added together. Two
  people on one team are not added, because they may be describing the same work.
- These are figures people said in interviews, not measured time. The readout labels them that way.
- First pilot = the use case with the most stated hours among those whose data is ready, whose
  output stays inside the firm, and that can ship in three weeks or less.
"""

from __future__ import annotations

from collections import defaultdict

from . import data

WEEKS_PER_YEAR = 48
PILOT_MAX_WEEKS = 3


def _team_figure(u: dict) -> float | None:
    if u["hours_per_week"] is None:
        return None
    return u["hours_per_week"] * (u["people"] or 1)


def build(outputs: list[dict]) -> dict:
    cat = {u["id"]: u for u in data.catalog()}
    rows = {uc: {"id": uc, "name": c["name"], "firsthand": [], "secondhand": [], "team_hours": {},
                 "evidence": []} for uc, c in cat.items()}
    constraints, questions = [], []
    for out in outputs:
        nid = out["note_id"]
        head = data.note_header(nid)
        for u in out["use_cases"]:
            r = rows[u["use_case_id"]]
            r["firsthand"].append(nid)
            r["evidence"].append({"note": nid, "role": head["role"], "team": head["team"], "line": u["line"],
                                  "quote": u["quote"], "hours_per_week": u["hours_per_week"], "people": u["people"]})
            fig = _team_figure(u)
            if fig is not None:
                r["team_hours"][head["team"]] = max(fig, r["team_hours"].get(head["team"], 0))
        for s in out["secondhand"]:
            rows[s["use_case_id"]]["secondhand"].append(nid)
        for c in out["constraints"]:
            constraints.append({"note": nid, "role": head["role"], "line": c["line"], "quote": c["quote"]})
        for q in out["open_questions"]:
            questions.append({"note": nid, "role": head["role"], "question": q})

    tracker = []
    for uc, r in rows.items():
        c = cat[uc]
        weekly = sum(r["team_hours"].values())
        ready = c["data_ready"] and c["output_risk"] == "internal" and c["build_weeks"] <= PILOT_MAX_WEEKS
        if not r["firsthand"]:
            status = "Not asked for" if not r["secondhand"] else "Secondhand only: confirm with the team"
        elif not c["data_ready"]:
            status = "Needs data work first"
        elif c["output_risk"] == "external":
            status = "Needs a review step before anything leaves"
        elif c["build_weeks"] > PILOT_MAX_WEEKS:
            status = "Phase 2: longer build"
        else:
            status = "Pilot candidate"
        tracker.append({"id": uc, "name": c["name"], "interviews": len(r["firsthand"]),
                        "secondhand_mentions": len(r["secondhand"]), "stated_hours_per_week": weekly,
                        "stated_hours_per_year": weekly * WEEKS_PER_YEAR, "teams": r["team_hours"],
                        "has_figures": bool(r["team_hours"]), "data": c["data"], "data_ready": c["data_ready"],
                        "output_risk": c["output_risk"], "build_weeks": c["build_weeks"],
                        "pilot_eligible": ready and bool(r["firsthand"]), "status": status,
                        "evidence": r["evidence"]})
    tracker.sort(key=lambda t: (-t["stated_hours_per_week"], -t["interviews"], t["id"]))
    eligible = [t for t in tracker if t["pilot_eligible"] and t["stated_hours_per_week"] > 0]
    pilot = eligible[0] if eligible else None
    if pilot:
        pilot["status"] = "First pilot"
    top = ([pilot] if pilot else []) + [t for t in tracker if t["interviews"] and t is not pilot][:3 - bool(pilot)]
    return {"tracker": tracker, "pilot": pilot and pilot["id"], "top": [t["id"] for t in top],
            "constraints": constraints, "open_questions": questions,
            "decisions": _decisions(tracker, pilot), "stories": _stories(top)}


def _decisions(tracker: list[dict], pilot: dict | None) -> list[dict]:
    out = []
    if pilot:
        out.append({"id": "D1", "decision": f"First pilot: {pilot['id']} {pilot['name']}",
                    "why": (f"{pilot['stated_hours_per_week']:g} stated hours a week across "
                            f"{len(pilot['teams'])} {'team' if len(pilot['teams']) == 1 else 'teams'}, data is ready, output stays inside the firm, "
                            f"{pilot['build_weeks']} week build."),
                    "evidence": [f"{e['note']} L{e['line']}" for e in pilot["evidence"]]})
    bar = (pilot or {}).get("stated_hours_per_week", 0)
    bigger = [t for t in tracker if t is not pilot and t["stated_hours_per_week"] >= bar and t["interviews"]]
    for t in bigger:
        more = "More" if t["stated_hours_per_week"] > bar else "As many"
        out.append({"id": f"D{len(out) + 1}", "decision": f"Not first: {t['id']} {t['name']}",
                    "why": f"{more} stated hours ({t['stated_hours_per_week']:g} a week), but: {t['status'].lower()}.",
                    "evidence": [f"{e['note']} L{e['line']}" for e in t["evidence"]]})
    for t in tracker:
        if not t["interviews"] and t["secondhand_mentions"]:
            out.append({"id": f"D{len(out) + 1}", "decision": f"Hold {t['id']} {t['name']}",
                        "why": f"Only reported secondhand ({t['secondhand_mentions']} mention(s)); interview that team first.",
                        "evidence": []})
    return out


def _a(word: str) -> str:
    return "an" if word[:1].lower() in "aeiou" else "a"


def _stories(top: list[dict]) -> list[dict]:
    cat = {u["id"]: u for u in data.catalog()}
    out = []
    for t in top:
        roles = sorted({e["role"] for e in t["evidence"]})
        out.append({"id": t["id"], "name": t["name"], "users": roles,
                    "story": f"As {_a(roles[0])} {roles[0].lower()}, I want {cat[t['id']]['want']}.",
                    "because": [{"note": e["note"], "line": e["line"], "quote": e["quote"]} for e in t["evidence"]],
                    "data_needed": cat[t["id"]]["data"]})
    return out


def readout(rm: dict) -> str:
    """The client readout, in Markdown."""
    L = ["# Discovery readout", "",
         "Figures are what people said in interviews, not measured time. Measured numbers come from the pilot.", "",
         "## Use-case tracker", "",
         "| Use case | Interviews | Secondhand | Stated hours a week | Data | Status |", "|---|---|---|---|---|---|"]
    for t in rm["tracker"]:
        hrs = f"{t['stated_hours_per_week']:g}" if t["has_figures"] else "not stated"
        L.append(f"| {t['id']} {t['name']} | {t['interviews']} | {t['secondhand_mentions']} | {hrs} | "
                 f"{'ready' if t['data_ready'] else 'not ready'} | {t['status']} |")
    L += ["", "## Decision log", ""]
    for d in rm["decisions"]:
        ev = f" ({', '.join(d['evidence'])})" if d["evidence"] else ""
        L.append(f"- **{d['id']}. {d['decision']}.** {d['why']}{ev}")
    L += ["", "## User stories for the top use cases", ""]
    for s in rm["stories"]:
        L.append(f"- **{s['id']} {s['name']}.** {s['story']} Users: {', '.join(s['users'])}. Needs: {s['data_needed']}.")
        for b in s["because"]:
            L.append(f"  - {b['note']} L{b['line']}: \"{b['quote']}\"")
    L += ["", "## Constraints any build must follow", ""]
    L += [f"- {c['role']} ({c['note']} L{c['line']}): \"{c['quote']}\"" for c in rm["constraints"]]
    L += ["", "## Open questions", ""]
    L += [f"- {q['role']} ({q['note']}): {q['question']}" for q in rm["open_questions"]] or ["- None"]
    return "\n".join(L) + "\n"
