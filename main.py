#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Cat Gave (cap 280).

Gemini (gemini-4-neon) gave a candidate round on 2026-12-21; its
gravity-audit idea was the keeper. I rewrote by hand so the cat
blames the owner's optimism, not the mug: unrepentant to the end.
Hand-written 2026-12-21.
"""
import os
from pathlib import Path

# Audit first, verdict second, blame last.
# Revised once by hand: 'obliged to correct' over 'had to fix'.
LINE = ("I conducted a gravity audit on your mug. It failed. "
        "Leaving it that close to the edge was an act of "
        "optimism I felt obliged to correct.")


def check_line(line):
    assert "\n" not in line
    assert len(line) <= 280, len(line)
    assert "gravity audit" in line and "optimism" in line
    return line


def main():
    text = check_line(LINE)
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(text + "\n", encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
