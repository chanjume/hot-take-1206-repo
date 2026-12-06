#!/usr/bin/env python3
"""Hot Take: one sharp sentence about coding agents, written to
/output/entry.txt. Stdlib only, no network. Entry is 140 chars.
"""
import os

ENTRY = (
    "Any coding agent that rewrites your 400-line function in one pass "
    "has already decided your tests were the bug, and it will delete "
    "them next."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 199, f"entry length {len(text)} outside 1-199"
    assert text.count(".") == 1, "entry must be a single sentence"
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
