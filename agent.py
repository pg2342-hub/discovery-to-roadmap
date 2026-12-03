"""Agents graded by golive-gate. Each takes one interview and returns the tracker update that stands
after the checks in d2r/guard.py.

keyword_agent  a keyword tagger over the same interviews (no model)
claude_replay  the recorded live Claude runs in runs/claude; golive run k replays runs/claude/run_k.jsonl (prompt v2; v1 runs are in runs/claude_v1)
"""

from __future__ import annotations

import json
from collections import defaultdict
from pathlib import Path

from golive_gate.runner import Response

from d2r.baseline import propose
from d2r.guard import finalize

RUNS = Path(__file__).resolve().parent / "runs" / "claude"


def keyword_agent(case_input: dict) -> dict:
    return finalize(propose(case_input["note_id"]), case_input["note_id"])


_calls: dict[str, int] = defaultdict(int)


def _recorded(k: int) -> dict:
    path = RUNS / f"run_{k}.jsonl"
    return {r["note_id"]: r for r in map(json.loads, path.read_text().splitlines()) if r}


def claude_replay(case_input: dict):
    nid = case_input["note_id"]
    _calls[nid] += 1
    rec = _recorded(_calls[nid])[nid]
    out = finalize(rec["proposal"], nid)
    out["usage"] = rec["usage"]
    return Response(output=out, cost_usd=rec["usage"].get("cost_usd", 0.0))
