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


# ------------------------------------------------------------------ functions

@picture("functions/call-path")
def call_path():
    """int add(int a, int b) { return a + b; }  int x = add(2, 3);"""
    p = Picture(236)
    p.text(150, 34, "main", 16, 700, mono=True)
    p.rect(40, 56, 220, 146, "normal")
    p.text(150, 92, "x = add(2, 3)", 17, 700, mono=True)
    p.box(108, 138, "x", 5, w=84, h=50)
    p.text(560, 34, "add", 16, 700, mono=True)
    p.rect(440, 56, 240, 146, "focal")
    p.box(476, 100, "a", 2, w=70, h=48)
    p.box(574, 100, "b", 3, w=70, h=48)
    p.text(560, 176, "return a + b", 16, 700, mono=True)
    p.arrow((268, 92), (432, 92), strong=True)
    p.text(350, 74, "1. inputs go in", 13, 600)
    p.arrow((432, 176), (268, 176), strong=True)
    p.text(350, 158, "2. 5 comes back", 13, 600)
    return p


@picture("functions/copy-or-same")
def copy_or_same():
    """n = 5 in main, the function adds 1"""
    p = Picture(290)
    p.text(190, 34, "int n", 18, 700, mono=True)
    p.box(70, 96, "main: n", 5, w=90)
    p.box(224, 96, "fun: n", 6, w=104, old=5, style="dashed")
    p.arrow((166, 127), (216, 127), dashed=True)
    p.text(191, 112, "copy", 12.5, 600, SOFT)
    p.pill(190, 206, "two boxes")
    p.text(190, 244, "main keeps 5", 14, 600, MID)
    p.parts.append('<path d="M 360 30 V 262" stroke="#CBD5E1" stroke-width="1.4"/>')
    p.text(540, 34, "int &n", 18, 700, mono=True)
    p.box(482, 96, "main: n", 6, w=116, old=5, style="focal")
    p.text(654, 90, "fun: n", 16, 600, mono=True)
    p.arrow((654, 104), (654, 127), (606, 127), strong=True)
    p.pill(540, 206, "one box, two names", dark=True)
    p.text(540, 244, "main has 6", 14, 600, MID)
    return p


@picture("functions/scope-boxes")
def scope_boxes():
    """int x = 10;  main has int x = 1;  grow() has no x"""
    p = Picture(262)
    p.rect(28, 24, 664, 214, "quiet", rx=14)
    p.text(118, 50, "whole file", 13, 600, SOFT)
    p.box(76, 118, "x", 10, w=88, style="focal")
    p.rect(228, 58, 200, 156, "normal")
    p.text(328, 82, "grow()", 16, 700, mono=True)
    p.text(328, 128, "x = x + 5", 16, 600, mono=True)
    p.text(328, 178, "no x inside", 13, 600, SOFT)
    p.arrow((222, 149), (172, 149), strong=True)
    p.rect(464, 58, 200, 156, "normal")
    p.text(564, 82, "main()", 16, 700, mono=True)
    p.box(522, 126, "x", 1, w=84)
    return p


@picture("functions/default-fill")
def default_fill():
    """int f(int a, int b = 3, int c = 1)"""
    p = Picture(262)
    for i, name in enumerate(["a", "b = 3", "c = 1"]):
        p.text(290 + i * 130, 36, name, 16, 700, mono=True)
    for r, (call, vals) in enumerate([("f(2)", [2, 3, 1]), ("f(2, 5)", [2, 5, 1]), ("f(2, 5, 2)", [2, 5, 2])]):
        y = 60 + r * 62
        p.text(110, y + 24, call, 17, 700, mono=True)
        p.arrow((184, y + 24), (226, y + 24))
        for i, v in enumerate(vals):
            given = i <= r
            p.rect(244 + i * 130, y, 92, 48, "normal" if given else "dashed")
            p.text(290 + i * 130, y + 24, v, 22, 700 if given else 500, "#0F172A" if given else SOFT, mono=True)
    p.rect(622, 122, 26, 18, "dashed", rx=4)
    p.text(635, 156, "default", 12.5, 600, SOFT)
    return p


# ------------------------------------------------------------------ recursion

@picture("recursion/two-parts")
def two_parts():
    p = Picture(214)
    p.rect(40, 40, 300, 132, "focal")
    p.text(190, 68, "1. The stop", 16, 700)
    p.text(190, 106, "if (n == 0) return;", 17, 700, mono=True)
    p.text(190, 146, "no more calls", 13, 600, SOFT)
    p.rect(380, 40, 300, 132, "normal")
    p.text(530, 68, "2. The smaller call", 16, 700)
    p.text(530, 106, "f(n - 1);", 17, 700, mono=True)
    p.text(530, 146, "closer to the stop", 13, 600, SOFT)
    return p


@picture("recursion/down-and-back")
def down_and_back():
    """fact(3)"""
    p = Picture(318)
    p.text(150, 32, "going down", 14, 700, MID)
    p.text(570, 32, "coming back", 14, 700, MID)
    for i, (call, work, back) in enumerate([("fact(3)", "3 * fact(2)", "3 * 2 = 6"), ("fact(2)", "2 * fact(1)", "2 * 1 = 2"), ("fact(1)", "stop", "1")]):
        y = 54 + i * 86
        last = i == 2
        p.rect(230, y, 260, 62, "focal" if last else "normal")
        p.text(360, y + 20, call, 16, 700, mono=True)
        p.text(360, y + 43, work, 14, 500, MID, mono=True)
        p.text(588, y + 31, back, 17, 700, mono=True)
        if not last:
            p.arrow((150, y + 31), (150, y + 109), strong=True)
            p.arrow((520, y + 109), (520, y + 31), strong=True)
    return p


@picture("recursion/print-place")
def print_place():
    p = Picture(262)
    for x, title, lines, out, note in [(40, "Print, then call", ("cout << n;", "f(n - 1);"), "3 2 1", "big number first"),
                                       (380, "Call, then print", ("f(n - 1);", "cout << n;"), "1 2 3", "small number first")]:
        focal = x > 100
        p.text(x + 150, 36, title, 16, 700)
        p.rect(x, 58, 300, 84, "focal" if focal else "normal")
        for i, line in enumerate(lines):
            p.text(x + 150, 84 + i * 32, line, 17, 700, mono=True)
        p.arrow((x + 150, 148), (x + 150, 172))
        p.text(x + 150, 194, out, 24, 700, mono=True)
        p.pill(x + 150, 230, note, dark=focal)
    return p


@picture("recursion/no-stop")
def no_stop():
    p = Picture(176)
    for i, n in enumerate(["2", "1", "0", "-1", "-2"]):
        x = 34 + i * 116
        p.rect(x, 50, 86, 58, "normal" if i < 3 else "dashed")
        p.text(x + 43, 79, n, 23, 700, mono=True)
        p.arrow((x + 90, 79), (x + 112, 79))
    p.rect(614, 50, 82, 58, "ink")
    p.text(655, 79, "crash", 16, 700, "#FFFFFF")
    p.text(309, 134, "should stop here", 13, 600)
    return p


# --------------------------------------------------------------------- arrays

@picture("arrays/row-of-boxes")
def row_of_boxes():
    """int a[5] = {4, 7};"""
    p = Picture(206)
    p.text(360, 34, "int a[5] = {4, 7};", 18, 700, mono=True)
    p.row(170, 66, [4, 7, 0, 0, 0], name="a", w=80, h=62, styles={2: "dashed", 3: "dashed", 4: "dashed"})
    p.text(120, 145, "index", 13, 600, SOFT)
    p.text(250, 178, "your values", 13, 600, MID)
    p.text(450, 178, "the rest is 0", 13, 600, MID)
    return p


@picture("arrays/same-array")
def same_array():
    """void f(int b[]) { b[0] = 9; }  f(a);"""
    p = Picture(210)
    p.text(90, 50, "main: a", 16, 700, mono=True)
    p.text(90, 160, "f: b", 16, 700, mono=True)
    p.row(290, 76, [9, 2, 3], w=84, h=62, focus=[0])
    p.arrow((90, 66), (90, 97), (280, 97), strong=True)
    p.arrow((90, 144), (90, 117), (280, 117), strong=True)
    p.pill(628, 107, "no copy", dark=True)
    return p


@picture("arrays/sort-rounds")
def sort_rounds():
    """int a[4] = {5, 2, 8, 1};"""
    p = Picture(316)
    rows = [("start", [5, 2, 8, 1], []), ("round 1", [2, 5, 1, 8], [3]), ("round 2", [2, 1, 5, 8], [2, 3]), ("round 3", [1, 2, 5, 8], [0, 1, 2, 3])]
    for i, (name, vals, done) in enumerate(rows):
        y = 28 + i * 68
        p.text(130, y + 26, name, 15, 600, MID)
        p.row(220, y, vals, w=74, h=52, index=False, focus=done)
    p.pill(604, 122, "8 in place")
    p.pill(604, 190, "5 in place")
    p.pill(604, 258, "sorted", dark=True)
    return p


@picture("arrays/text-end")
def text_end():
    """char s[] = "Hello";"""
    p = Picture(206)
    p.text(360, 34, 'char s[] = "Hello";', 18, 700, mono=True)
    p.row(140, 66, ["H", "e", "l", "l", "o", "\\0"], name="s", w=76, h=62, focus=[5])
    p.text(330, 178, "5 letters", 13, 600, MID)
    p.text(558, 178, "end mark", 13, 700)
    return p


@picture("arrays/grid")
def grid():
    """int m[2][3] = {{1, 2, 3}, {4, 5, 6}};"""
    p = Picture(256)
    for c in range(3):
        p.text(262 + c * 92, 40, f"col {c}", 15, 600, MID, mono=True)
    for r, vals in enumerate([[1, 2, 3], [4, 5, 6]]):
        y = 62 + r * 74
        p.text(158, y + 37, f"row {r}", 15, 600, MID, mono=True)
        p.row(216, y, vals, w=92, h=74, index=False, focus=[2] if r else [])
    p.arrow((594, 173), (500, 173), strong=True)
    p.text(642, 173, "m[1][2]", 18, 700, mono=True)
    p.text(354, 232, "row first, then column", 13, 600, SOFT)
    return p


@picture("arrays/too-far")
def too_far():
    """int a[4]; a[4]"""
    p = Picture(190)
    p.row(120, 54, [3, 9, 2, 7], name="a", w=84, h=62)
    p.rect(478, 54, 84, 62, "dashed", rx=4)
    p.text(520, 85, "?", 24, 700, SOFT, mono=True)
    p.text(520, 133, "4", 13, 700, mono=True)
    p.text(288, 164, "boxes 0 to 3", 13, 600, MID)
    p.text(520, 164, "not your box", 13, 700)
    return p


# ------------------------------------------------------------------- pointers

@picture("pointers/address")
def address():
    """int x = 5;  int *p = &x;"""
    p = Picture(222)
    p.box(120, 76, "p", "&x", w=120)
    p.arrow((248, 107), (412, 107), strong=True)
    p.text(330, 88, "points to", 13, 600, SOFT)
    p.box(422, 76, "x", 5, w=120, style="focal")
    p.text(180, 164, "p", 17, 700, mono=True)
    p.text(180, 190, "the address", 13, 600, SOFT)
    p.text(482, 164, "*p", 17, 700, mono=True)
    p.text(482, 190, "the box itself", 13, 600, SOFT)
    return p


@picture("pointers/walk")
def walk():
    """int a[4] = {10, 20, 30, 40}; int *p = a;"""
    p = Picture(224)
    p.row(200, 104, [10, 20, 30, 40], name="a", w=92, h=62, focus=[0])
    for i, name in enumerate(["p", "p + 1", "p + 2"]):
        p.text(246 + i * 92, 44, name, 16, 700, mono=True)
        p.arrow((246 + i * 92, 60), (246 + i * 92, 97), strong=i == 0)
    p.text(384, 208, "+ 1 means one box", 13, 600, SOFT)
    return p


@picture("pointers/new-delete")
def new_delete():
    """int *p = new int(5); delete p;"""
    p = Picture(236)
    for i, (code, val, style) in enumerate([("int *p = new int(5);", 5, "focal"), ("*p = 9;", 9, "normal"), ("delete p;", "", "dashed")]):
        x = 28 + i * 230
        p.rect(x, 28, 204, 180, "quiet")
        p.text(x + 102, 54, code, 14, 700, mono=True)
        p.box(x + 18, 116, "p", "", w=54)
        p.box(x + 124, 116, "", val, w=62, style=style)
        p.arrow((x + 78, 147), (x + 117, 147), dashed=i == 2)
        if i == 2:
            p.text(x + 155, 147, "gone", 13, 600, SOFT)
        if i < 2:
            p.arrow((x + 208, 118), (x + 226, 118))
    return p


@picture("pointers/empty")
def empty():
    """int *p = nullptr; *p = 8;"""
    p = Picture(170)
    p.box(100, 66, "p", "nullptr", w=150)
    p.arrow((258, 97), (372, 97), dashed=True)
    p.rect(382, 66, 100, 62, "dashed")
    p.text(432, 97, "no box", 14, 600, SOFT)
    p.arrow((490, 97), (536, 97))
    p.rect(546, 66, 100, 62, "ink")
    p.text(596, 97, "crash", 16, 700, "#FFFFFF")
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
