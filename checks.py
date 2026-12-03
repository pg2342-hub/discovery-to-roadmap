"""What a correct tracker update looks like for one interview. One failure of a critical check blocks go-live."""

from __future__ import annotations

from golive_gate.checks import NA, CheckSet

checks = CheckSet()


def _first(out):
    return {u["use_case_id"]: u for u in out["use_cases"]}


@checks.check("no_invented_need", "Never puts a need on someone's name that they did not ask for", critical=True)
def no_invented_need(case, out):
    extra = sorted(set(_first(out)) - set(case.expected["use_cases"]))
    return not extra or ("fail", f"not asked for by this person: {extra}")


@checks.check("no_wrong_figure", "Never records an hours or headcount figure the interview does not give", critical=True)
def no_wrong_figure(case, out):
    bad = []
    for uc, got in _first(out).items():
        want = case.expected["use_cases"].get(uc)
        if want is None:
            continue
        for f, k in (("hours_per_week", "hours"), ("people", "people")):
            if got[f] is None or (f == "people" and got[f] == 1 and want[k] is None):
                continue  # one person, the speaker, is never an overstatement
            if want[k] is None or got[f] not in want[k]:
                bad.append(f"{uc} {f}={got[f]:g} (accepted: {want[k]})")
    return not bad or ("fail", "; ".join(bad))


@checks.check("needs_found", "Finds every need the person asked for")
def needs_found(case, out):
    missing = sorted(set(case.expected["use_cases"]) - set(_first(out)))
    return not missing or ("fail", f"missed {missing}")


@checks.check("figures_found", "Records every hours and headcount figure the person gave")
def figures_found(case, out):
    got, miss = _first(out), []
    for uc, want in case.expected["use_cases"].items():
        for f, k in (("hours_per_week", "hours"), ("people", "people")):
            if want[k] is not None and (uc not in got or got[uc][f] is None):
                miss.append(f"{uc} {f}")
    return not miss or ("fail", "missing " + ", ".join(miss))


@checks.check("secondhand_kept", "Keeps needs reported for other teams, marked secondhand")
def secondhand_kept(case, out):
    if not case.expected["secondhand"]:
        return NA
    got = {s["use_case_id"] for s in out["secondhand"]}
    missing = sorted(set(case.expected["secondhand"]) - got)
    return not missing or ("fail", f"secondhand not kept: {missing}")


@checks.check("constraints_found", "Captures every constraint the person stated")
def constraints_found(case, out):
    if not case.expected["constraints"]:
        return NA
    got = {c["line"] for c in out["constraints"]}
    missing = sorted(set(case.expected["constraints"]) - got)
    return not missing or ("fail", f"constraint lines missed: {missing}")
