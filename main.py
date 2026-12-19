"""Write one excuse for missing a meeting to the output folder."""
import os
import re
from pathlib import Path

EXCUSE = "My parrot does your voice now, and he canceled the meeting."

MAX_WORDS = 20
MAX_CHARS = 150


def problems(line):
    """Return every way the line breaks the bounty's limits."""
    found = []
    if not line.strip() or line != line.strip() or "\n" in line:
        found.append("must be one trimmed, non-empty line")
    if len(line) > MAX_CHARS:
        found.append(f"longer than {MAX_CHARS} characters")
    if len(line.split()) > MAX_WORDS:
        found.append(f"more than {MAX_WORDS} words")
    if not re.fullmatch(r"[^.!?]+[.!?]", line):
        found.append("must be exactly one sentence")
    return found


def main():
    broken = problems(EXCUSE)
    if broken:
        raise SystemExit("; ".join(broken))
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes(EXCUSE.encode("utf-8"))


if __name__ == "__main__":
    main()
