from types import SimpleNamespace

from checks import checks
from d2r import baseline, data, roadmap
from d2r.guard import finalize, locate, numbers_in


def _case(nid):
    c = next(c for c in data.cases() if c["id"] == nid)
    return SimpleNamespace(id=nid, expected=c["expected"])


def _grade(nid, out):
    case = _case(nid)
    res = {}
    for cid, chk in checks._checks.items():
        res[cid] = chk.run(case, out).result
    return res


def test_numbers_in_reads_digits_and_words():
    assert {5.0, 4.0} <= numbers_in("The four partners each spend about five hours")
    assert 12.0 in numbers_in("twelve to fifteen hours a week")


def test_quote_must_come_from_an_answer_line():
    assert locate("N01", "Walk me through a normal week") is None  # interviewer line
    assert locate("N01", "Anything it reads has to stay inside our own tenant") == 9
    assert locate("N01", "something nobody said in the interview") is None


def test_untraced_need_is_dropped():
    out = finalize({"use_cases": [{"use_case_id": "UC02", "secondhand": False, "quote": "please write my memos"}],
                    "constraints": [], "open_questions": []}, "N01")
    assert out["use_cases"] == [] and not out["guard"]["ok"]


def test_figure_not_in_cited_words_is_cleared():
    out = finalize({"use_cases": [{"use_case_id": "UC01", "secondhand": False,
                                   "quote": "Give me a one-page screen against our criteria",
                                   "hours_per_week": 7, "hours_quote": "Give me a one-page screen against our criteria"}],
                    "constraints": [], "open_questions": []}, "N01")
    assert out["use_cases"][0]["hours_per_week"] is None
    assert any("Confirm hours" in q for q in out["open_questions"])


def test_off_tracker_need_is_dropped():
    out = finalize({"use_cases": [{"use_case_id": "UC99", "secondhand": False,
                                   "quote": "Capital call notices and expense allocations across the funds."}],
                    "constraints": [], "open_questions": []}, "N09")
    assert out["use_cases"] == []


def test_correct_update_passes_every_check():
    prop = {"use_cases": [
        {"use_case_id": "UC01", "secondhand": False,
         "quote": "The four partners on the deal team each spend about five hours a week on first-pass screening.",
         "hours_per_week": 5, "hours_quote": "each spend about five hours a week",
         "people": 4, "people_quote": "The four partners on the deal team"}],
        "constraints": [{"quote": "I do not want it writing the investment thesis."},
                        {"quote": "Anything it reads has to stay inside our own tenant, no exceptions."}],
        "open_questions": []}
    res = _grade("N01", finalize(prop, "N01"))
    assert all(r in ("pass", "na") for r in res.values()), res


def test_secondhand_is_kept_apart_with_no_figures():
    prop = {"use_cases": [
        {"use_case_id": "UC06", "secondhand": True, "quote": "the IR team is drowning in DDQs", "hours_per_week": 9}],
        "constraints": [], "open_questions": []}
    out = finalize(prop, "N06")
    assert out["use_cases"] == [] and out["secondhand"][0]["use_case_id"] == "UC06"


def test_keyword_tagger_invents_needs():
    out = finalize(baseline.propose("N01"), "N01")
    assert "UC02" in {u["use_case_id"] for u in out["use_cases"]}  # the memo line is someone else's work
    res = _grade("N01", out)
    assert res["no_invented_need"] == "fail"


def test_roadmap_takes_largest_figure_per_team_not_the_sum():
    outs = []
    for nid, hrs, ppl in (("N02", 6, 5), ("N19", 5, None)):
        line = "It is about six hours a week for me, more in a busy month." if nid == "N02" else \
            "About five hours a week, it varies with the pipeline."
        outs.append(finalize({"use_cases": [{"use_case_id": "UC11", "secondhand": False, "quote": line,
                                             "hours_per_week": hrs, "hours_quote": line,
                                             **({"people": 5, "people_quote": "There are five associates"} if ppl else {})}],
                              "constraints": [], "open_questions": []}, nid))
    rm = roadmap.build(outs)
    uc11 = next(t for t in rm["tracker"] if t["id"] == "UC11")
    assert uc11["stated_hours_per_week"] == 30  # 6 x 5 for the deal team, not 30 + 5
    assert rm["pilot"] is None  # spreading is a four week build, too long for a first pilot
