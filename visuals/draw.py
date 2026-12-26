#!/usr/bin/env python3
"""Draw every picture of the guide.

    uv run python visuals/draw.py            draw all
    uv run python visuals/draw.py loops      draw one folder

Pictures go to docs/assets/<folder>/<name>.png. SVG files are only temporary.
"""

from __future__ import annotations

import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image

from kit import MID, SOFT, Picture

ROOT = Path(__file__).resolve().parent.parent
RENDER = Path.home() / ".cursor/skills/lab-guide-diagrams/scripts/render_diagram.py"
PICTURES = {}


def picture(name):
    def keep(fn):
        PICTURES[name] = fn
        return fn
    return keep


# ------------------------------------------------------------------------ kit

@picture("kit/shapes")
def kit_shapes():
    p = Picture(470)
    p.text(105, 34, "variable", 13, 600, SOFT)
    p.box(63, 78, "x", 5)
    p.text(300, 34, "new value", 13, 600, SOFT)
    p.box(245, 78, "x", 6, w=110, old=5, style="focal")
    p.text(560, 34, "pointer", 13, 600, SOFT)
    p.box(455, 78, "p", "", w=70)
    p.box(600, 78, "x", 5, w=70)
    p.arrow((490, 109), (592, 109), strong=True)
    p.text(200, 190, "array", 13, 600, SOFT)
    p.row(100, 212, [4, 8, 6], name="a", focus=[1])
    p.text(550, 190, "function calls", 13, 600, SOFT)
    p.card(465, 212, "fun(2)", ["n = 2"], style="focal")
    p.card(465, 296, "main()", ["x = 5"])
    p.table(60, 320, ["Round", "i", "Prints"], [[1, 1, "1"], [2, 2, "2"]], [90, 90, 120], focus=1)
    return p


# ---------------------------------------------------------------------- start

@picture("start/boxes")
def start_boxes():
    """int a = 5;  int b = a++;  a = a + b;"""
    p = Picture(236)
    steps = [("int a = 5;", ("5", None), None), ("int b = a++;", ("6", "5"), ("5", None)), ("a = a + b;", ("11", "6"), ("5", None))]
    for i, (code, a, b) in enumerate(steps):
        x = 28 + i * 230
        p.rect(x, 28, 204, 180, "focal" if i == 2 else "quiet")
        p.text(x + 102, 54, code, 16, 700, mono=True)
        p.box(x + 14, 116, "a", a[0], w=96 if a[1] else 76, old=a[1])
        if b:
            p.box(x + 122, 116, "b", b[0], w=68)
        if i < 2:
            p.arrow((x + 208, 118), (x + 226, 118))
    return p


@picture("start/type-steps")
def start_types():
    """5 / 2.0 : look at both sides, the bigger type wins."""
    p = Picture(204)
    p.rect(40, 50, 130, 66, "normal")
    p.text(105, 83, "5", 26, 700, mono=True)
    p.text(105, 140, "int", 16, 600, MID, mono=True)
    p.text(200, 83, "/", 26, 700, mono=True)
    p.rect(230, 50, 130, 66, "normal")
    p.text(295, 83, "2.0", 26, 700, mono=True)
    p.text(295, 140, "double", 16, 600, MID, mono=True)
    p.arrow((376, 83), (452, 83))
    p.rect(466, 50, 210, 66, "focal")
    p.text(571, 83, "2.5", 26, 700, mono=True)
    p.text(571, 140, "double", 16, 700, mono=True)
    p.text(571, 168, "double wins", 13, 500, SOFT)
    return p


# ---------------------------------------------------------------------- loops

@picture("loops/loop-path")
def loop_path():
    p = Picture(290)
    y, h = 96, 72
    for x, w, top, code, style in [(34, 138, "Start", "int i = 1", "normal"), (218, 138, "Test", "i <= 3", "focal"),
                                   (424, 118, "Body", "cout << i", "normal"), (586, 100, "Change", "i++", "normal")]:
        p.rect(x, y, w, h, style)
        p.text(x + w / 2, y + 22, top, 13, 600, SOFT)
        p.text(x + w / 2, y + 48, code, 16, 700, mono=True)
    p.arrow((178, 132), (211, 132))
    p.arrow((362, 132), (417, 132), strong=True)
    p.text(389, 116, "true", 13, 600)
    p.arrow((548, 132), (579, 132))
    p.arrow((636, 90), (636, 46), (287, 46), (287, 89))
    p.text(462, 32, "go back, test again", 13, 600, MID)
    p.arrow((287, 174), (287, 221))
    p.text(312, 197, "false", 13, 600)
    p.rect(218, 228, 138, 38, "quiet")
    p.text(287, 247, "leave the loop", 14, 600)
    return p


@picture("loops/while-rounds")
def while_rounds():
    """int n = 3; while (n > 0) { cout << n << " "; n--; }"""
    p = Picture(214)
    for i, n in enumerate([3, 2, 1, 0]):
        x = 40 + i * 164
        last = n == 0
        p.box(x + 24, 62, "n", n, w=100, style="focal" if last else "normal")
        p.text(x + 74, 148, f"{n} > 0", 16, 600, mono=True)
        p.pill(x + 74, 178, "false: stop" if last else "true: print", dark=last)
        if not last:
            p.arrow((x + 134, 93), (x + 178, 93))
    return p


@picture("loops/for-table")
def for_table():
    """for (int i = 2; i <= 6; i += 2) cout << i << " ";"""
    p = Picture(254)
    p.table(70, 32, ["Round", "i", "i <= 6 ?", "Prints"],
            [["1", "2", "true", "2"], ["2", "4", "true", "4"], ["3", "6", "true", "6"], ["-", "8", "false", "stop"]],
            [110, 130, 180, 160], focus=3)
    return p


@picture("loops/test-first-or-last")
def test_first_or_last():
    p = Picture(300)
    for x, title, first, second, note in [(46, "while", "Test", "Body", "0 or more rounds"), (386, "do-while", "Body", "Test", "1 or more rounds")]:
        focal = title == "do-while"
        p.text(x + 144, 36, title, 18, 700, mono=True)
        p.rect(x + 74, 62, 140, 52, "focal" if first == "Body" else "normal")
        p.text(x + 144, 88, first, 17, 700)
        p.rect(x + 74, 156, 140, 52, "normal")
        p.text(x + 144, 182, second, 17, 700)
        p.arrow((x + 144, 120), (x + 144, 149))
        p.arrow((x + 220, 182), (x + 254, 182), (x + 254, 88), (x + 221, 88))
        p.pill(x + 144, 254, note, dark=focal)
    p.parts.append('<path d="M 360 30 V 270" stroke="#CBD5E1" stroke-width="1.4"/>')
    return p


@picture("loops/off-by-one")
def off_by_one():
    p = Picture(236)
    for y, code, count, note in [(36, "i < 5", 4, "4 rounds"), (138, "i <= 5", 5, "5 rounds")]:
        p.text(92, y + 30, code, 20, 700, mono=True)
        for i in range(1, 6):
            on = i <= count
            p.rect(176 + (i - 1) * 74, y, 62, 60, ("focal" if i == 5 else "normal") if on else "dashed")
            p.text(207 + (i - 1) * 74, y + 30, i, 23, 700 if on else 500, "#0F172A" if on else "#94A3B8", mono=True)
        p.pill(622, y + 30, note, dark=count == 5)
    return p


@picture("loops/stop-and-skip")
def stop_and_skip():
    """for i = 1..5: if (i == 2) continue; if (i == 4) break; print i"""
    p = Picture(206)
    data = [(1, "print", "normal"), (2, "continue", "dashed"), (3, "print", "normal"), (4, "break", "focal"), (5, "never runs", "quiet")]
    for k, (i, what, style) in enumerate(data):
        x = 40 + k * 132
        p.box(x + 14, 62, "i", i, w=84, style=style)
        if what in ("continue", "break"):
            p.pill(x + 56, 152, what, dark=what == "break")
        else:
            p.text(x + 56, 152, what, 14, 600, MID if what == "print" else SOFT)
        if k < 3:
            p.arrow((x + 106, 93), (x + 138, 93))
    p.text(92 + 132, 181, "skip this round", 12.5, 500, SOFT)
    p.text(96 + 396, 181, "leave the loop", 12.5, 500, SOFT)
    p.parts.append('<path d="M 552 48 V 138" stroke="#0F172A" stroke-width="3" stroke-linecap="round"/>')
    return p


@picture("loops/nested-grid")
def nested_grid():
    """for row 1..2, for col 1..3: print row * col"""
    p = Picture(268)
    p.text(410, 34, "inner loop: col", 14, 600, MID)
    for c in range(1, 4):
        p.text(290 + (c - 1) * 120, 66, f"col = {c}", 15, 600, mono=True)
    for r in range(1, 3):
        y = 88 + (r - 1) * 84
        p.text(130, y + 31, f"row = {r}", 16, 700, mono=True)
        p.arrow((186, y + 31), (228, y + 31))
        for c in range(1, 4):
            p.rect(244 + (c - 1) * 120, y, 92, 62, "focal" if r == 1 else "normal")
            p.text(290 + (c - 1) * 120, y + 31, r * c, 24, 700, mono=True)
            if c < 3:
                p.arrow((340 + (c - 1) * 120, y + 31), (360 + (c - 1) * 120, y + 31))
    p.text(130, 34, "outer loop: row", 14, 600, MID)
    p.text(640, 119, "row 1 first", 13, 600, SOFT)
    p.text(640, 203, "then row 2", 13, 600, SOFT)
    return p


@picture("loops/sneaky-semicolon")
def sneaky_semicolon():
    p = Picture(226)
    p.text(190, 34, "What you see", 14, 600, SOFT)
    p.rect(40, 56, 300, 138, "quiet")
    p.text(64, 90, "for (...) ;", 18, 700, mono=True, anchor="start")
    p.text(64, 124, "{", 18, 700, mono=True, anchor="start")
    p.text(100, 124, "sum += i;", 18, 700, mono=True, anchor="start")
    p.text(64, 158, "}", 18, 700, mono=True, anchor="start")
    p.arrow((354, 125), (384, 125))
    p.text(540, 34, "What C++ does", 14, 600, SOFT)
    p.rect(400, 56, 280, 56, "focal")
    p.text(540, 84, "loop, empty body", 16, 700)
    p.arrow((540, 118), (540, 134))
    p.rect(400, 140, 280, 56, "normal")
    p.text(540, 168, "{ sum += i; }  one time", 16, 700, mono=False)
    return p


# ------------------------------------------------------------------------ run

def check(path: Path) -> str:
    im = Image.open(path).convert("RGBA")
    colors = im.getcolors(1 << 24) or []
    strongest = max((max(c[:3]) - min(c[:3]) for _, c in colors if c[3] > 200), default=0)
    size = path.stat().st_size / 1024
    # The slate greys of the kit differ by at most 39 between channels.
    bad = [m for m, wrong in (("has color", strongest > 45), ("over 300 KB", size > 300), ("not 2x", im.width != 1440),
                              ("corner not clear", im.getpixel((0, 0))[3] != 0)) if wrong]
    return f"{size:5.0f} KB  {path.relative_to(ROOT)}  {'PROBLEM: ' + ', '.join(bad) if bad else 'ok'}"


def main() -> int:
    only, failed = sys.argv[1:], False
    for name, fn in PICTURES.items():
        if only and name.split("/")[0] not in only:
            continue
        out = (ROOT / "visuals/samples" if name.startswith("kit/") else ROOT / "docs/assets") / f"{name}.png"
        out.parent.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory() as tmp:
            svg = Path(tmp, "p.svg")
            svg.write_text(fn().svg())
            subprocess.run([sys.executable, str(RENDER), str(svg), str(out)], check=True, capture_output=True)
        line = check(out)
        failed |= "PROBLEM" in line
        print(line)
    return int(failed)


if __name__ == "__main__":
    sys.exit(main())
