"""Record one live Claude run over all 20 interviews: runs/claude/run_<k>.jsonl.

    ANTHROPIC_API_KEY=... python scripts/record_claude.py --run 1
"""

from __future__ import annotations

import argparse
import json
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from d2r import claude_agent, data  # noqa: E402


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", type=int, required=True)
    ap.add_argument("--workers", type=int, default=5)
    ap.add_argument("--out", default="runs/claude")
    a = ap.parse_args()

    def one(nid):
        err = None
        for attempt in range(4):
            try:
                return claude_agent.run(nid)
            except Exception as e:  # rate limits, overloaded
                err = e
                time.sleep(5 * (attempt + 1))
        raise err

    with ThreadPoolExecutor(a.workers) as ex:
        recs = list(ex.map(one, data.note_ids()))
    out = ROOT / a.out / f"run_{a.run}.jsonl"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("".join(json.dumps(r) + "\n" for r in recs))
    cost = sum(r["usage"]["cost_usd"] for r in recs)
    print(f"run {a.run}: {len(recs)} interviews, ${cost:.2f}")


if __name__ == "__main__":
    main()
