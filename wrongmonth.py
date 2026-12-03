"""A hop is kept only when the chunk names March."""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
for _name in ['hopreceipt']:
    sys.path.insert(0, str(ROOT / "projects" / _name))

import hopreceipt

def _keep(directory, text: str) -> dict:
    folder = Path(directory)
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / "kept.txt"
    body = text if text.endswith("\n") else text + "\n"
    path.write_text(body, encoding="utf-8")
    return {"status": "kept", "saved": True, "path": str(path)}


def _refuse(reason: str) -> dict:
    return {"status": "refused", "saved": False, "reason": reason}

def ship(directory, chunk):
    traced = hopreceipt.trace([{"query": "date", "chunk": chunk, "why_next": ""}])
    if "March" not in traced["hops"][0]["chunk"]:
        return _refuse("month")
    return _keep(directory, traced["hops"][0]["chunk"])
