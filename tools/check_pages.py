#!/usr/bin/env python3
"""Check that lesson pages are short and easy to read.

    uv run python tools/check_pages.py              every page in docs/
    uv run python tools/check_pages.py --selftest   prove that a long page fails

Limits: 600 words of main text, and 12 words per sentence on average.
Code, included questions, drawers and HTML are not counted.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

DOCS = Path(__file__).resolve().parent.parent / "docs"
MAX_WORDS, MAX_SENTENCE = 600, 12


def main_text(md: str) -> tuple[str, str]:
    """Return (all counted text, only the sentences)."""
    md = re.sub(r"<!--.*?-->", "", md, flags=re.S)
    md = re.sub(r"^( *)```.*?^\1```", "", md, flags=re.S | re.M)
    kept, in_drawer = [], False
    for line in md.split("\n"):
        if line.startswith("???"):
            in_drawer = True
            continue
        if in_drawer and (line.startswith("    ") or not line.strip()):
            continue
        in_drawer = False
        if line.lstrip().startswith("--8<--"):
            continue
        kept.append(line)
    # Inline code goes first: a "<" inside it is not the start of an HTML tag.
    text = re.sub(r"`[^`\n]*`", " code ", "\n".join(kept))
    text = re.sub(r"</?[A-Za-z][^>]*>", " ", text)
    text = re.sub(r"!\[[^\]]*\]\([^)]*\)(\{[^}]*\})?", " ", text)
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)(\{[^}]*\})?", r"\1", text)
    text = re.sub(r"^[!]{3} \S+ ?\"?([^\"\n]*)\"?", r"\1", text, flags=re.M)
    prose = "\n".join(l for l in text.split("\n") if not l.lstrip().startswith(("|", "#")))
    return text, prose


def words(text: str) -> list[str]:
    text = re.sub(r"`[^`]*`", " code ", text)
    text = re.sub(r"\+\+[a-z0-9]+(\+[a-z0-9]+)*\+\+", " key ", text)
    return re.findall(r"[A-Za-z][A-Za-z'-]*", text)


def measure(md: str) -> tuple[int, float]:
    text, prose = main_text(md)
    clean = re.sub(r"`[^`]*`", " code ", prose)
    parts = [words(p) for p in re.split(r"[.!?:](?:\s|\*|$)|\n\s*\n|\n\s*(?:[-*]|\d+\.)\s", clean)]
    parts = [p for p in parts if p]
    return len(words(text)), sum(map(len, parts)) / max(len(parts), 1)


def problems(name: str, md: str) -> list[str]:
    count, average = measure(md)
    out = []
    if count > MAX_WORDS:
        out.append(f"{name}: {count} words, the limit is {MAX_WORDS}")
    if average > MAX_SENTENCE:
        out.append(f"{name}: {average:.1f} words per sentence, the limit is {MAX_SENTENCE}")
    return out


def main() -> int:
    if "--selftest" in sys.argv:
        short = "# Loop\n\nA loop repeats code. It stops when the test is false.\n\n??? note \"More\"\n    " + "word " * 900
        long_page = "# Loop\n\n" + "A loop repeats code. " * 200
        long_sentence = "# Loop\n\n" + "a loop is a thing that " * 6 + "stops."
        tricky = "Look at `<` here.\n\n" + "A loop repeats code. " * 200 + "\n\n<p>End.</p>"
        plus = "Install g++ now.\n\n" + "A loop repeats code. " * 200 + "\n\nPress ++f5++ now."
        ok = problems("p", plus) and problems("t", tricky) and not problems("s", short) and problems("l", long_page) and problems("x", long_sentence)
        print("selftest passed" if ok else "selftest FAILED")
        return 0 if ok else 1
    bad = []
    for page in sorted(DOCS.rglob("*.md")):
        if "_bank" in page.parts:
            continue
        md = page.read_text()
        name = str(page.relative_to(DOCS))
        count, average = measure(md)
        print(f"{count:5} words  {average:4.1f} per sentence  {name}")
        bad += problems(name, md)
    print("\n".join(bad) or "OK")
    return bool(bad)


if __name__ == "__main__":
    sys.exit(main())
