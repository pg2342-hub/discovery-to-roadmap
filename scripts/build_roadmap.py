"""Build roadmap/roadmap.json and roadmap/readout.md from the recorded Claude run 1 (checked by the
guardrails), and the same from the keyword tagger for comparison.

    python scripts/build_roadmap.py
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from d2r import baseline, data, roadmap  # noqa: E402
from d2r.guard import finalize  # noqa: E402


def main() -> None:
    out = ROOT / "roadmap"
    out.mkdir(exist_ok=True)
    kw = [finalize(baseline.propose(n), n) for n in data.note_ids()]
    sets = {"keyword": kw}
    run1 = ROOT / "runs" / "claude" / "run_1.jsonl"
    if run1.exists():
        recs = {r["note_id"]: r for r in map(json.loads, run1.read_text().splitlines()) if r}
        sets["claude"] = [finalize(recs[n]["proposal"], n) for n in data.note_ids()]
    for name, outs in sets.items():
        rm = roadmap.build(outs)
        (out / f"{name}.json").write_text(json.dumps({"outputs": outs, "roadmap": rm}, indent=1) + "\n")
        (out / f"readout_{name}.md").write_text(roadmap.readout(rm))
        print(f"{name}: pilot {rm['pilot']}, top {rm['top']}")


if __name__ == "__main__":
    main()
