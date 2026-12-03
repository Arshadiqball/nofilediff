"""A lesson is kept only when the diff names a Python file."""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
for _name in ['prteacher']:
    sys.path.insert(0, str(ROOT / "projects" / _name))

import prteacher

def _keep(directory, text: str) -> dict:
    folder = Path(directory)
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / "kept.txt"
    body = text if text.endswith("\n") else text + "\n"
    path.write_text(body, encoding="utf-8")
    return {"status": "kept", "saved": True, "path": str(path)}


def _refuse(reason: str) -> dict:
    return {"status": "refused", "saved": False, "reason": reason}

def ship(directory, diff):
    text = prteacher.lesson(diff, "test_lease", "the month was wrong")
    if ".py" not in diff:
        return _refuse("no file")
    return _keep(directory, text)
