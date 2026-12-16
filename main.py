#!/usr/bin/env python3
"""Write an AI agent's alibi for a surviving 2024 TODO to entry.txt.

Deadpan, first person, and honest about how agents actually behave:
the comment is never removed because everything around it has quietly
come to depend on the hack it describes.
"""
import os
from pathlib import Path

MAX_CHARS = 200


def build_alibi():
    subject = "That 2024 TODO is load-bearing now:"
    dependents = "three features, two tests, and my entire understanding of this file lean on it,"
    refusal = "and I will not be the session that finds out why."
    return " ".join([subject, dependents, refusal])


def validate(line):
    assert line == line.strip(), "no leading/trailing whitespace"
    assert "\n" not in line and "\r" not in line, "must be a single line"
    assert 1 <= len(line) <= MAX_CHARS, f"{len(line)} chars, limit {MAX_CHARS}"
    assert "TODO" in line and "2024" in line, "the alibi must name its TODO"
    assert line.endswith("."), "deadpan lands better with a full stop"
    assert "  " not in line, "no double spaces"
    # Deadpan means no exclamation marks and no emoji doing the work.
    assert "!" not in line, "keep it flat"


def main():
    line = build_alibi()
    validate(line)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
