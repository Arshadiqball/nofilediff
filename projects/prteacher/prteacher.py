"""prteacher — a merged change becomes a lesson."""
from __future__ import annotations


def lesson(diff: str, test_name: str, why: str) -> str:
    if not diff.strip() or not test_name.strip() or not why.strip():
        raise ValueError("diff, test_name, and why required")
    return "\n".join([
        "# Lesson",
        "",
        "What changed:",
        diff.strip(),
        "",
        "Why:",
        why.strip(),
        "",
        "Proof:",
        test_name.strip(),
        "",
    ])
