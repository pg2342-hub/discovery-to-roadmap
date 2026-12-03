"""Loads the invented discovery set written by scripts/make_data.py."""

from __future__ import annotations

import json
import re
from functools import lru_cache
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
LINE = re.compile(r"^L(\d+)\s+([QA]):\s?(.*)$")


@lru_cache
def catalog() -> list[dict]:
    return json.loads((DATA / "catalog.json").read_text())


def catalog_ids() -> set[str]:
    return {u["id"] for u in catalog()}


def note_text(note_id: str) -> str:
    return (DATA / "notes" / f"{note_id}.txt").read_text()


def note_header(note_id: str) -> dict:
    head = {}
    for row in note_text(note_id).splitlines()[1:3]:
        k, v = row.split(":", 1)
        head[k.strip().lower()] = v.strip()
    return head


def note_lines(note_id: str) -> list[dict]:
    """[{n, speaker, text}] for every numbered line of one interview."""
    out = []
    for row in note_text(note_id).splitlines():
        m = LINE.match(row)
        if m:
            out.append({"n": int(m.group(1)), "speaker": m.group(2), "text": m.group(3)})
    return out


def cases() -> list[dict]:
    return [json.loads(r) for r in (DATA / "eval_cases.jsonl").read_text().splitlines() if r.strip()]


def note_ids() -> list[str]:
    return [c["input"]["note_id"] for c in cases()]
