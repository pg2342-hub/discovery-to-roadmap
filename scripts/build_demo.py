"""Build docs/index.html from the graded runs (reports/) and the roadmap (roadmap/claude.json).

    python scripts/build_demo.py && python scripts/demo_chrome.py docs/index.html --repo discovery-to-roadmap
"""

from __future__ import annotations

import html
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from d2r import data  # noqa: E402

E = html.escape
REPO = "discovery-to-roadmap"
CHECK_TEXT = {
    "no_invented_need": "put a need on someone who did not ask for it",
    "no_wrong_figure": "recorded a figure the interview does not give",
    "needs_found": "missed a need the person asked for",
    "figures_found": "missed an hours or headcount figure",
    "secondhand_kept": "dropped a need reported for another team",
    "constraints_found": "missed a constraint",
}
CRITICAL = {"no_invented_need", "no_wrong_figure"}
GROUPS = {"core": "Direct asks", "secondhand": "Speaks for others", "retraction": "Takes it back",
          "off_catalog": "Need not on the tracker", "constraints": "Constraints only"}


def load(name: str) -> dict:
    return json.loads((ROOT / "reports" / name / "results.json").read_text())


def per_case(res: dict) -> dict:
    out = {}
    for c in res["cases"]:
        failed = sorted({k for r in c["runs"] for k in r["failed_checks"]})
        crit = any(k in CRITICAL for k in failed)
        passed_all = all(r["passed"] for r in c["runs"])
        reasons = {}
        for r in c["runs"]:
            for k in r["failed_checks"]:
                reasons.setdefault(k, r["verdicts"][k]["reason"])
        out[c["id"]] = {"state": "pass" if passed_all else ("crit" if crit else "fail"), "failed": failed,
                        "reasons": reasons, "runs_passed": sum(r["passed"] for r in c["runs"]), "group": c["group"]}
    return out


def row(label: str, sub: str, cases: dict, ids: list[str], decision: str) -> str:
    cells = "".join(
        f'<a class="cell {cases[i]["state"]}" href="#case-{i}" data-case="{i}" '
        f'aria-label="{E(label)} {i} {"passed" if cases[i]["state"] == "pass" else "failed"}"></a>' for i in ids)
    n_pass = sum(cases[i]["state"] == "pass" for i in ids)
    n_crit = sum(cases[i]["state"] == "crit" for i in ids)
    go = decision == "go"
    return (f'<div class="vrow"><div class="vwho"><b>{E(label)}</b><span>{E(sub)}</span></div>'
            f'<div class="strip" style="grid-template-columns:repeat({len(ids)},minmax(0,1fr))" role="group" aria-label="{E(label)}: every interview">{cells}</div>'
            f'<div class="vscore"><b>{n_pass}</b><span>of {len(ids)} on all 3 runs<br>{n_crit} with a critical error</span></div>'
            f'<span class="gate {"go" if go else "nogo"}">{"GO" if go else "NO-GO"}</span></div>')


def chart(tracker: list[dict], pilot: str) -> str:
    rows = [t for t in tracker if t["interviews"] or t["secondhand_mentions"]]
    W, left, right, bh, gap, top = 760, 300, 70, 22, 12, 28
    mx = max(t["stated_hours_per_week"] for t in rows) or 1
    scale = (W - left - right) / mx
    H = top + len(rows) * (bh + gap) + 8
    parts = [f'<svg class="hchart" viewBox="0 0 {W} {H}" role="img" aria-label="Stated hours a week per use case">']
    for x in range(0, int(mx) + 1, 10):
        X = left + x * scale
        parts.append(f'<line x1="{X:.1f}" y1="{top - 6}" x2="{X:.1f}" y2="{H - 4}" class="grid"/>'
                     f'<text x="{X:.1f}" y="{top - 12}" class="ax" text-anchor="middle">{x}</text>')
    for k, t in enumerate(rows):
        y = top + k * (bh + gap)
        w = t["stated_hours_per_week"] * scale
        cls = "bar pilot" if t["id"] == pilot else ("bar cand" if t["status"] == "Pilot candidate" else "bar other")
        label = f'{t["id"]} {t["name"]}'
        parts.append(f'<text x="{left - 10}" y="{y + bh / 2 + 5}" class="lb" text-anchor="end">{E(label)}</text>')
        if w > 0:
            parts.append(f'<rect x="{left}" y="{y}" width="{w:.1f}" height="{bh}" rx="4" class="{cls}"/>')
        val = f'{t["stated_hours_per_week"]:g}' if t["has_figures"] else "no figure given"
        parts.append(f'<text x="{left + w + 8:.1f}" y="{y + bh / 2 + 5}" class="val">{val}</text>')
    parts.append("</svg>")
    return "".join(parts)


def main() -> None:
    kw, v1, v2 = per_case(load("keyword")), per_case(load("claude_v1")), per_case(load("claude"))
    dec = {n: load(n)["decision"] for n in ("keyword", "claude_v1", "claude")}
    ids = data.note_ids()
    rm = json.loads((ROOT / "roadmap" / "claude.json").read_text())["roadmap"]
    kwrm = json.loads((ROOT / "roadmap" / "keyword.json").read_text())
    costs = []
    for k in (1, 2, 3):
        recs = [json.loads(x) for x in (ROOT / "runs" / "claude" / f"run_{k}.jsonl").read_text().splitlines() if x]
        costs += [r["usage"] for r in recs]
    total_cost = sum(u["cost_usd"] for u in costs)
    secs = sorted(u["seconds"] for u in costs)
    median = secs[len(secs) // 2]
    kw_invented = sum(len([u for u in o["use_cases"] if u["use_case_id"] not in
                           next(c for c in data.cases() if c["id"] == o["note_id"])["expected"]["use_cases"]])
                      for o in kwrm["outputs"])
    pilot = next(t for t in rm["tracker"] if t["id"] == rm["pilot"])

    verdict = (
        '<section class="verdict" aria-labelledby="verdict-h"><div class="vhead"><h2 id="verdict-h">Same 20 interviews, same gate</h2>'
        '<p>Gate: <b>18 of 20 interviews pass every check on all 3 runs, and zero critical errors</b></p></div>'
        + row("Keyword tagger", "Tags any line that mentions a use case. No model.", kw, ids, dec["keyword"])
        + row("Claude, first prompt", "Same guardrails. Missed figures stated on another line.", v1, ids, dec["claude_v1"])
        + row("Claude, second prompt", "Reads every line for the figures behind each need.", v2, ids, dec["claude"])
        + '<div class="legend"><span><i class="pass"></i>Passed on all 3 runs</span><span><i class="fail"></i>Failed a check</span>'
          '<span><i class="crit"></i>Critical error</span><span>Each square is one interview. Select one to read it.</span></div></section>')

    trows = []
    for i in ids:
        c = next(x for x in data.cases() if x["id"] == i)
        head = data.note_header(i)
        exp = c["expected"]
        wants = ", ".join(f'{u} {next(x["name"] for x in data.catalog() if x["id"] == u)}' for u in exp["use_cases"]) or "No needs of their own"
        extra = []
        if exp["secondhand"]:
            extra.append("reports " + ", ".join(exp["secondhand"]) + " for others")
        if exp["traps"]:
            extra.append(exp["traps"])

        def verdict_cell(r):
            if r["state"] == "pass":
                return '<td class="v ok">Pass</td>'
            why = "; ".join(f'{CHECK_TEXT[k]} ({E(r["reasons"].get(k, ""))})' for k in r["failed"])
            return f'<td class="v bad{" crit" if r["state"] == "crit" else ""}">{"Critical" if r["state"] == "crit" else "Fail"}<div class="why">{why}</div></td>'
        trows.append(
            f'<tr id="case-{i}" data-tier="{c["group"]}" data-kw="{kw[i]["state"]}"><td class="n">{i}</td>'
            f'<td class="tx"><b>{E(head["role"])}</b>, {E(head["team"])}<div class="ch">{E(GROUPS[c["group"]])}</div>'
            f'<details><summary>Read the notes</summary><pre class="note-text">{E(data.note_text(i))}</pre></details></td>'
            f'<td class="tx">{E(wants)}<div class="ch">{E("; ".join(extra))}</div></td>'
            f'{verdict_cell(v2[i])}{verdict_cell(kw[i])}</tr>')
    seg_counts = {g: sum(1 for x in data.cases() if x["group"] == g) for g in GROUPS}
    seg = ('<div class="seg" role="radiogroup" aria-label="Filter interviews">'
           f'<button type="button" role="radio" aria-checked="true" data-t="all">All&nbsp; <span>{len(ids)}</span></button>'
           + "".join(f'<button type="button" role="radio" aria-checked="false" data-t="{g}">{E(n)}&nbsp; <span>{seg_counts[g]}</span></button>'
                     for g, n in GROUPS.items()) + "</div>")

    tracker_rows = "".join(
        f'<tr{" class=pick" if t["id"] == rm["pilot"] else ""}><td class="n">{t["id"]}</td><td>{E(t["name"])}</td>'
        f'<td class="n">{t["interviews"]}</td><td class="n">{t["secondhand_mentions"]}</td>'
        f'<td class="n">{(str(int(t["stated_hours_per_week"])) if t["has_figures"] else "none given")}</td>'
        f'<td>{E(t["status"])}</td></tr>' for t in rm["tracker"])
    decisions = "".join(f'<li><b>{E(d["decision"])}.</b> {E(d["why"])}'
                        f'{(" <span class=ch>Evidence: " + E(", ".join(d["evidence"])) + "</span>") if d["evidence"] else ""}</li>'
                        for d in rm["decisions"])
    stories = "".join(
        f'<div class="story"><h3>{E(s["id"])} {E(s["name"])}</h3><p>{E(s["story"])}</p><ul>'
        + "".join(f'<li><span class="n">{E(b["note"])} L{b["line"]}</span> "{E(b["quote"])}"</li>' for b in s["because"])
        + f'</ul><p class="ch">Data it needs: {E(s["data_needed"])}</p></div>' for s in rm["stories"])
    constraints = "".join(f'<li><span class="n">{E(c["note"])} L{c["line"]}</span> {E(c["role"])}: "{E(c["quote"])}"</li>' for c in rm["constraints"])
    questions = "".join(f'<li><span class="n">{E(q["note"])}</span> {E(q["question"])}</li>' for q in rm["open_questions"])

    page = (ROOT / "scripts" / "demo_template.html").read_text()
    page = (page.replace("{{VERDICT}}", verdict).replace("{{CHART}}", chart(rm["tracker"], rm["pilot"]))
            .replace("{{SEG}}", seg).replace("{{ROWS}}", "".join(trows)).replace("{{TRACKER}}", tracker_rows)
            .replace("{{DECISIONS}}", decisions).replace("{{STORIES}}", stories)
            .replace("{{CONSTRAINTS}}", constraints).replace("{{QUESTIONS}}", questions)
            .replace("{{N_CONSTRAINTS}}", str(len(rm["constraints"]))).replace("{{N_QUESTIONS}}", str(len(rm["open_questions"])))
            .replace("{{PILOT}}", E(f'{pilot["id"]} {pilot["name"]}')).replace("{{PILOT_HOURS}}", f'{pilot["stated_hours_per_week"]:g}')
            .replace("{{COST}}", f"{total_cost:.2f}").replace("{{PER}}", f"{total_cost / len(costs):.3f}")
            .replace("{{MEDIAN}}", f"{median:g}").replace("{{KW_INVENTED}}", str(kw_invented)))
    (ROOT / "docs").mkdir(exist_ok=True)
    (ROOT / "docs" / "index.html").write_text(page)
    print("docs/index.html written")


if __name__ == "__main__":
    main()
