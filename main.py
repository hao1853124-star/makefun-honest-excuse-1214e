#!/usr/bin/env python3
"""Three-day audit for the honest deadline excuse.

The line works as a confession in three acts: day one avoidance,
day two overengineering, today deleting the overengineering.  The
punchline admits we are back at Monday, with only better notes to
show for the week.  This validator keeps the three acts in order,
bans the stock excuses a boss has heard a thousand times, and
writes the surviving line to /output/entry.txt.
"""

import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ENTRY = HERE / "entry.txt"
OUT = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
CAP = 280
ACTS = ("first day avoiding it", "second day overcomplicating it",
        "today deleting the overcomplication")
PUNCHLINE = "back to Monday with better notes"
STOCK = ("traffic", "my computer crashed", "the dog", "spam folder",
         "waiting on feedback", "synergy", "bandwidth")


def read_entry() -> str:
    raw = ENTRY.read_bytes()
    if raw.startswith(b"\xef\xbb\xbf"):
        raise SystemExit("BOM detected; confessions start clean")
    if raw.endswith((b"\n", b"\r")):
        raise SystemExit("no trailing newline; the excuse ends at the full stop")
    return raw.decode("utf-8")


def audit(line: str) -> list[str]:
    problems = []
    if "\n" in line or "\r" in line:
        problems.append("one line only; a paragraph is a performance review")
    if not 1 <= len(line) <= CAP:
        problems.append(f"{len(line)} chars, cap is {CAP}")
    for act in ACTS:
        if act not in line:
            problems.append(f"missing act: {act!r}")
    positions = [line.index(act) for act in ACTS if act in line]
    if positions != sorted(positions):
        problems.append("the three days must stay in chronological order")
    if PUNCHLINE not in line:
        problems.append("the Monday punchline is the whole point")
    if line.index("overcomplicating") > line.index("deleting"):
        problems.append("you cannot delete the overcomplication before building it")
    for stock in STOCK:
        if stock in line.lower():
            problems.append(f"stock excuse banned: {stock}")
    if not line.startswith("I spent"):
        problems.append("own it from the first word: 'I spent'")
    if not line.endswith("."):
        problems.append("end with a full stop, not a plea")
    if line.count("overcomplicat") != 2:
        problems.append("the overcomplication must be built once and deleted once")
    for blame in ("you ", "your ", "they ", "the team"):
        if blame in line.lower():
            problems.append(f"honest means no blame-shifting: {blame.strip()!r}")
    if not 20 <= len(line.split()) <= 32:
        problems.append("long enough to confess, short enough to survive the meeting")
    return problems


def main() -> int:
    line = read_entry()
    problems = audit(line)
    if problems:
        raise SystemExit("entry rejected: " + "; ".join(problems))
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "entry.txt").write_text(line, encoding="utf-8")
    if (OUT / "entry.txt").read_bytes() != ENTRY.read_bytes():
        raise SystemExit("round-trip check failed: output bytes differ")
    print(f"OK: {len(line)} chars, three acts intact -> {OUT / 'entry.txt'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
