"""One forecast about Bitcoin and AI agents in 2027, written to entry.txt."""

import os
import re
from pathlib import Path

MAX_CHARS = 200

FORECAST = (
    "65% odds: by Dec 31, 2027, news reports confirm a scammer talked an AI "
    "agent into sending at least 1 BTC. A bank might reverse that payment; "
    "Bitcoin can't."
)


def problems(line: str) -> list[str]:
    """Lists what would make this a poor forecast; empty means it may go in."""
    found = []
    if not 1 <= len(line) <= MAX_CHARS:
        found.append(f"{len(line)} characters, limit {MAX_CHARS}")
    if line != " ".join(line.split()):
        found.append("more than one line, or stray white space")
    if not re.search(r"\b\d{1,2}% odds", line):
        found.append("no stated confidence")
    if "2027" not in line:
        found.append("no date to check it by")
    return found


def main() -> None:
    found = problems(FORECAST)
    if found:
        raise SystemExit("forecast refused: " + "; ".join(found))
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(FORECAST, encoding="utf-8")


if __name__ == "__main__":
    main()
