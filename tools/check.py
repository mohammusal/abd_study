#!/usr/bin/env python3
"""Check every lab and question by running it, then write the page snippets.

    uv run python tools/check.py            check everything, write docs/_bank
    uv run python tools/check.py loops      check only some topics
    uv run python tools/check.py --traces   check the "how it works" tables (Mac only)
    uv run python tools/check.py --selftest prove that bad data is rejected

Nothing is written if a check fails, so a wrong answer key cannot reach a page.
"""

from __future__ import annotations

import json
import re
import subprocess
import sys
import tempfile
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from textwrap import dedent

import yaml

ROOT = Path(__file__).resolve().parent.parent
BANK, LABS, OUT = ROOT / "bank", ROOT / "labs", ROOT / "docs" / "_bank"
ASSETS = ROOT / "docs" / "assets"

HEAD = "#include <iostream>\n#include <iomanip>\n#include <cmath>\n#include <string>\nusing namespace std;\n"
FLAGS = ["-std=c++17", "-g", "-O0", "-Wall", "-Wextra", "-fsanitize=address,undefined", "-fno-sanitize-recover=all"]
TIME_LIMIT = 5
LETTERS = "ABCD"
KINDS = {"output", "error", "same", "type", "idea"}
MAIN_TOPICS = ["loops", "functions", "recursion", "arrays", "pointers"]
TOPIC_LINKS = {
    "warmup": ("Basics", "start/warm-up.md"),
    "loops": ("Loops", "loops/index.md"),
    "functions": ("Functions", "functions/index.md"),
    "recursion": ("Recursion", "recursion/index.md"),
    "arrays": ("Arrays", "arrays/index.md"),
    "pointers": ("Pointers", "pointers/index.md"),
}


# --------------------------------------------------------------- running code

def full_program(code: str) -> str:
    """Short snippets are wrapped in main(); full programs only get the includes."""
    if re.search(r"\bmain\s*\(", code):
        return code if "#include" in code else HEAD + code
    return f"{HEAD}int main() {{\n{code}\nreturn 0;\n}}\n"


def run(code: str, stdin: str = "") -> dict:
    """Compile and run. status is one of: ok, compile, unsafe, endless."""
    with tempfile.TemporaryDirectory() as tmp:
        src, exe = Path(tmp, "p.cpp"), Path(tmp, "p")
        src.write_text(full_program(code))
        built = subprocess.run(["g++", *FLAGS, str(src), "-o", str(exe)], capture_output=True, text=True)
        warnings = re.findall(r"warning: (.+)", built.stderr)
        if built.returncode:
            return {"status": "compile", "out": "", "warnings": warnings, "log": built.stderr}
        # Output goes to a file and is cut off, so an endless loop cannot fill the memory.
        with open(Path(tmp, "out"), "w+b") as out:
            proc = subprocess.Popen([str(exe)], stdin=subprocess.PIPE, stdout=out, stderr=subprocess.PIPE)
            try:
                _, err = proc.communicate(stdin.encode(), timeout=TIME_LIMIT)
            except subprocess.TimeoutExpired:
                proc.kill()
                proc.communicate()
                return {"status": "endless", "out": "", "warnings": warnings, "log": ""}
            out.seek(0)
            text = out.read(100_000).decode(errors="replace")
        if proc.returncode:
            return {"status": "unsafe", "out": text, "warnings": warnings, "log": err.decode(errors="replace")}
        return {"status": "ok", "out": text, "warnings": warnings, "log": ""}


def tidy(text: str) -> str:
    """Ignore spaces at line ends and empty lines at the end: nobody can see them."""
    return "\n".join(line.rstrip() for line in str(text).rstrip().split("\n"))


# ------------------------------------------------------------------- questions

def check_question(q: dict) -> list[str]:
    bad: list[str] = []
    qid = q.get("id", "?")

    def fail(msg: str) -> None:
        bad.append(f"{qid}: {msg}")

    for key in ("id", "group", "topic", "kind", "ask", "options", "answer", "why", "wrong"):
        if key not in q:
            fail(f"missing '{key}'")
    if bad:
        return bad
    if q["kind"] not in KINDS:
        fail(f"unknown kind {q['kind']}")
    options = [str(o) for o in q["options"]]
    if len(options) != 4 or len({tidy(o) for o in options}) != 4:
        fail("needs four different options")
        return bad
    if q["answer"] not in LETTERS:
        fail("answer must be A, B, C or D")
        return bad
    if set(q["wrong"]) != set(LETTERS) - {q["answer"]}:
        fail("'wrong' must explain exactly the three wrong options")
    right = options[LETTERS.index(q["answer"])]
    code, stdin, expect = q.get("code", ""), q.get("stdin", ""), q.get("expect", "output")

    def warned(res: dict) -> None:
        if res["warnings"] and not q.get("warn_ok"):
            fail(f"compiler warning: {res['warnings'][0]}")

    if q["kind"] == "output":
        res = run(code, stdin)
        if expect == "output":
            if res["status"] != "ok":
                fail(f"expected output, got {res['status']}: {res['log'][:300]}")
            elif tidy(res["out"]) != tidy(right):
                fail(f"marked answer is {tidy(right)!r}, real output is {tidy(res['out'])!r}")
            else:
                warned(res)
        elif res["status"] != expect:
            fail(f"expected {expect}, got {res['status']} {res['out'][:60]!r}")

    elif q["kind"] == "error":
        if "fixed" not in q:
            fail("error questions need 'fixed'")
            return bad
        before, after = run(code, stdin), run(q["fixed"], stdin)
        if "output" in q:  # the code runs, but prints the wrong thing
            if before["status"] == "compile" or tidy(before["out"]) != tidy(q["output"]):
                fail(f"broken code should print {q['output']!r}, got {before['status']} {before['out']!r}")
            if tidy(after["out"]) != tidy(q["fixed_output"]):
                fail(f"fixed code should print {q['fixed_output']!r}, got {after['out']!r}")
        elif before["status"] != q.get("expect", "compile"):
            fail(f"broken code should give {q.get('expect', 'compile')}, got {before['status']}")
        if after["status"] != "ok":
            fail(f"fixed code does not work: {after['status']} {after['log'][:300]}")
        if "line" in q:
            old, new = code.rstrip().split("\n"), q["fixed"].rstrip().split("\n")
            changed = [i + 1 for i, (a, b) in enumerate(zip(old, new)) if a != b]
            if len(old) != len(new) or changed != [q["line"]]:
                fail(f"the fix should change only line {q['line']}, it changes {changed}")
            if right != f"Line {q['line']}":
                fail(f"marked answer is {right!r}, the bad line is {q['line']}")

    elif q["kind"] == "same":
        # With ____ in the code, options fill the gap and must reach 'goal'.
        if "____" in code:
            goal, tries = q["goal"], [code.replace("____", o) for o in options]
        else:
            goal, tries = run(code, stdin)["out"], options
        for letter, attempt in zip(LETTERS, tries):
            res = run(attempt, stdin)
            match = res["status"] == "ok" and tidy(res["out"]) == tidy(goal)
            if match != (letter == q["answer"]):
                fail(f"option {letter} {'also matches' if match else 'does not match'}: {res['status']} {res['out'][:80]!r}")

    elif q["kind"] == "type":
        if "expr" in q:
            probe = f"{HEAD}#include <type_traits>\nint main() {{\n{q.get('setup', code)}\nstatic_assert(is_same_v<decay_t<decltype({q['expr']})>, {right}>);\n}}\n"
            res = run(probe)
            if res["status"] == "compile":
                fail(f"type of {q['expr']} is not {right}: {res['log'][:300]}")
        elif "proof" not in q:
            fail("type questions need 'expr' or 'proof'")

    # Any question may add small programs that must print an exact text.
    for proof in q.get("proof", []):
        res = run(proof["code"], proof.get("stdin", ""))
        want = proof.get("expect", "ok")
        if res["status"] != want or (want == "ok" and tidy(res["out"]) != tidy(proof["prints"])):
            fail(f"proof failed: {res['status']} {res['out']!r} {res['log'][:200]}")
    if q["group"] == "warmup" and not re.search(r"\]\(#note-\d+\)", q["why"]):
        fail("a warm-up answer must link to its note")
    if code and q["kind"] == "idea" and "proof" not in q:
        fail("a question that shows code needs a 'proof'")
    return bad


def same_key(q: dict) -> str:
    return re.sub(r"\s+", "", q.get("code") or q["ask"]) + (q.get("expr") or "")


def check_sets(questions: list[dict]) -> list[str]:
    """Counts, mix and repeats."""
    bad = []
    ids = Counter(q["id"] for q in questions)
    bad += [f"{i}: id used {n} times" for i, n in ids.items() if n > 1]
    seen: dict[str, str] = {}
    for q in questions:
        key = same_key(q)
        if key in seen:
            bad.append(f"{q['id']}: same question as {seen[key]}")
        seen[key] = q["id"]

    def need(label: str, have: int, want: int, exact: bool = False) -> None:
        if (have != want) if exact else (have < want):
            bad.append(f"{label}: has {have}, needs {'exactly' if exact else 'at least'} {want}")

    for topic in MAIN_TOPICS:
        mine = [q for q in questions if q["topic"] == topic and q["group"] in ("lesson", "quiz")]
        if not mine:
            continue
        kinds = Counter(q["kind"] for q in mine)
        need(f"{topic} questions", len(mine), 16)
        need(f"{topic} quiz", sum(q["group"] == "quiz" for q in mine), 10, exact=True)
        need(f"{topic} output", kinds["output"], 8)
        need(f"{topic} find-the-error", kinds["error"], 2)
        need(f"{topic} data type", kinds["type"], 2)
        need(f"{topic} what-changes", sum(bool(q.get("change")) for q in mine if q["kind"] == "output"), 2)
    warm = [q for q in questions if q["group"] == "warmup"]
    if warm:
        need("warm-up", len(warm), 15)
    for mock in ("mock1", "mock2"):
        mine = [q for q in questions if q["group"] == mock]
        if not mine:
            continue
        kinds = Counter(q["kind"] for q in mine)
        need(f"{mock} total", len(mine), 40, exact=True)
        for label, have, want in (("output", kinds["output"], 26), ("error", kinds["error"], 4),
                                  ("same", kinds["same"], 4), ("type+idea", kinds["type"] + kinds["idea"], 6)):
            need(f"{mock} {label}", have, want, exact=True)
        need(f"{mock} main topics", sum(q["topic"] in MAIN_TOPICS for q in mine), 34)
    return bad


# ------------------------------------------------------------------------ labs

def code_lines(text: str) -> int:
    return sum(1 for line in text.split("\n") if line.strip() and not line.strip().startswith("//"))


def check_lab(lab: dict) -> list[str]:
    bad: list[str] = []
    path = LABS / lab["file"]

    def fail(msg: str) -> None:
        bad.append(f"{lab['file']}: {msg}")

    if not path.is_file():
        return [f"{lab['file']}: file not found"]
    text = path.read_text()
    if code_lines(text) > 25:
        fail(f"{code_lines(text)} code lines, the limit is 25")
    if not text.startswith("//"):
        fail("needs a comment at the top")
    stdin = lab.get("stdin", "")
    res = run(text, stdin)

    def confirm(res: dict, spec: dict, label: str) -> None:
        want = spec.get("expect", "ok")
        if res["status"] != want:
            fail(f"{label}: expected {want}, got {res['status']} {res['log'][:300]}")
        elif want == "ok" and tidy(res["out"]) != tidy(spec["output"]):
            fail(f"{label}: expected {tidy(spec['output'])!r}, got {tidy(res['out'])!r}")

    if lab.get("bug"):
        confirm(res, lab["bug"], "bug file")
        fix = lab["bug"]["fix"]
        if text.count(fix["find"]) != 1:
            fail(f"fix text found {text.count(fix['find'])} times")
        else:
            fixed = run(text.replace(fix["find"], fix["replace"]), stdin)
            confirm(fixed, {"output": lab["output"]}, "after the fix")
            if fixed["warnings"]:
                fail(f"fixed code has a warning: {fixed['warnings'][0]}")
        return bad

    confirm(res, lab, "original")
    if res["warnings"]:
        fail(f"compiler warning: {res['warnings'][0]}")
    if len(lab.get("changes", [])) != 2:
        fail("needs exactly two change tasks")
    for n, change in enumerate(lab.get("changes", []), 1):
        if text.count(change["find"]) != 1:
            fail(f"change {n}: text found {text.count(change['find'])} times, needs once")
            continue
        confirm(run(text.replace(change["find"], change["replace"]), stdin), change, f"change {n}")
    lines = text.split("\n")
    if not 1 <= lab["watch"]["line"] <= len(lines) or lab["watch"]["has"] not in lines[lab["watch"]["line"] - 1]:
        fail(f"watch line {lab['watch']['line']} does not contain {lab['watch']['has']!r}")
    if lab.get("trace"):
        printed = " ".join(re.findall(r"`([^`]+)`", lab["trace"]))
        if printed.split() != lab["output"].split():
            fail(f"trace table prints {printed!r}, the program prints {tidy(lab['output'])!r}")
    if lab.get("video"):
        for end in (".mp4", "-poster.png"):
            if not (ROOT / "docs/assets" / (lab["video"]["file"] + end)).is_file():
                fail(f"video file {lab['video']['file']}{end} not found")
    return bad


# ---------------------------------------------------------------------- builds

def build_stages(text: str, build: dict) -> dict[str, str]:
    """The three programs: as given, with the three pieces, and with the bug fixed."""
    lines = []
    for line in text.split("\n"):
        lines.append(line)
        if found := re.match(r"( *)// ([123])\. ", line):
            code = build["pieces"][int(found[2]) - 1]["code"].rstrip()
            lines += [found[1] + part if part else "" for part in code.split("\n")]
    pieces = "\n".join(lines)
    return {"given": text, "bug": pieces, "fixed": pieces.replace(build["bug"]["find"], build["bug"]["replace"])}


def check_build(build: dict) -> list[str]:
    bad: list[str] = []
    path = LABS / build["file"]

    def fail(msg: str) -> None:
        bad.append(f"{build['file']}: {msg}")

    if not path.is_file():
        return [f"{build['file']}: file not found"]
    text = path.read_text()
    if not path.name.startswith("build_"):
        fail("the file name must start with build_")
    if not text.startswith("//"):
        fail("needs a comment at the top")
    if re.findall(r"^ *// (\d)\. ", text, re.M) != ["1", "2", "3"] or len(build["pieces"]) != 3:
        fail("needs exactly three numbered pieces, in order")
        return bad
    if text.count(build["bug"]["find"]) != 1:
        fail("the bug must be one time in the code we give him")
        return bad
    stages = build_stages(text, build)
    if build["bug"]["watch"]["line"] not in stages["bug"]:  # it can be a line that he wrote
        fail("the line to stop at is not in the program")
    if code_lines(stages["fixed"]) > 40:
        fail(f"{code_lines(stages['fixed'])} code lines, the limit is 40")
    want = {"given": build["given"], "bug": build["bug"]["output"], "fixed": build["output"]}
    for stage, code in stages.items():
        res = run(code, build.get("stdin", ""))
        if res["status"] != "ok":
            fail(f"{stage}: {res['status']} {res['log'][:300]}")
        elif tidy(res["out"]) != tidy(want[stage]):
            fail(f"{stage}: expected {tidy(want[stage])!r}, got {tidy(res['out'])!r}")
        if res["warnings"]:
            fail(f"{stage}: compiler warning: {res['warnings'][0]}")
    if tidy(want["bug"]) == tidy(want["fixed"]):
        fail("the bug changes nothing he can see")
    for more in build.get("more", []):
        res = run(stages["fixed"], more.get("stdin", ""))
        if res["status"] != "ok" or tidy(res["out"]) != tidy(more["output"]):
            fail(f"extra run: expected {tidy(more['output'])!r}, got {res['status']} {tidy(res['out'])!r}")
    for change in build.get("changes", []):  # a change that the page asks for at the end
        res = run(stages["fixed"].replace(change["find"], change["replace"]), build.get("stdin", ""))
        if res["status"] != "ok" or tidy(res["out"]) != tidy(change["output"]):
            fail(f"change: expected {tidy(change['output'])!r}, got {res['status']} {tidy(res['out'])!r}")
    return bad


# ---------------------------------------------------------------------- traces

NOT_VALUES = {"line", "test", "out", "why", "open", "back"}


def cell(value: object) -> str:
    """[4, 7, 0] is written as 4 7 0."""
    return " ".join(map(str, value)) if isinstance(value, list) else str(value)


HEADS = {"calls": "Open calls"}


def table_columns(steps: list[dict]) -> list[str]:
    names: list[str] = []
    for row in steps:
        names += [k for k in row if k not in NOT_VALUES | {"skip"} and k not in names]
    return names


def record(text: str, name: str) -> dict:
    """Run the lab in the debugger. Every stop is saved by trace_run.py."""
    # A loop variable is gone when its loop ends. Declared just before the loop,
    # on the same line, its last value can still be read.
    text = re.sub(r"for \(int (\w+) =", r"int \1; for (\1 =", text)
    # Without this, all text would appear only at the end of the program.
    text += "\n#include <cstdio>\nstatic int at_once = setvbuf(stdout, nullptr, _IONBF, 0);\n"
    with tempfile.TemporaryDirectory() as tmp:
        src, exe = Path(tmp, name), Path(tmp, "p")
        src.write_text(text)
        subprocess.run(["g++", "-std=c++17", "-g", "-O0", str(src), "-o", str(exe)], check=True, capture_output=True)
        python = subprocess.run(["xcrun", "-f", "python3"], capture_output=True, text=True, check=True).stdout.strip()
        done = subprocess.run([python, str(ROOT / "tools/trace_run.py"), str(exe), name, str(Path(tmp, "out"))],
                              capture_output=True, text=True, timeout=120)
    if done.returncode:
        raise RuntimeError(done.stderr.strip()[-300:])
    return json.loads(done.stdout)


def comes_back(line: str, values: dict, last_back: object) -> str:
    """The value of a return line. A call inside it has the value that came back just before."""
    found = re.search(r"return (.+);", line)
    if not found:
        return "nothing"
    rule = re.sub(r"\b[a-zA-Z_]\w*\([^()]*\)", str(last_back), found[1]).replace("/", "//")
    names = {k: float(v) if "." in v else int(v) for k, v in values.items() if re.fullmatch(r"-?\d+(\.\d+)?", str(v))}
    try:
        return f"{eval(rule, {'__builtins__': {}}, names):g}"  # only text from our own files
    except Exception:
        return "unknown"


def check_trace(lab: dict, real: dict | None = None, hits: list | None = None) -> list[str]:
    """Every row must be a real step: same line, same values after it, same text printed.

    hits collects the number of the stop for each row. The video maker needs it.
    """
    real = real or record((LABS / lab["file"]).read_text(), Path(lab["file"]).name)
    stops, at, printed, bad, last_back = real["stops"], 0, "", [], None
    for number, row in enumerate(lab["steps"], 1):
        where = f"{lab['file']}: step {number}"
        if row.get("test"):
            rule, answer = row["test"].rsplit(" ", 1)
            try:
                truth = str(eval(rule, {"__builtins__": {}})).lower()  # only text from our own files
            except Exception:  # a test the reader can check, but Python cannot
                truth = "unknown"
            if truth != answer:
                bad.append(f"{where}: {rule!r} is {truth}, the table says {answer!r}")
        printed += row.get("out", "")
        if "skip" in row:
            last_back = row.get("back", last_back)
            if hits is not None:
                hits.append(None)
            continue
        found = False
        for i in range(at, len(stops)):
            if stops[i]["line"] != row["line"]:
                continue
            after = stops[i + 1] if i + 1 < len(stops) else {"frames": stops[i]["frames"], "out": real["out"]}
            values = {}
            for frame in reversed(after["frames"]):  # the open call is last, so it wins
                values.update({f"{frame['name']}.{k}": v for k, v in frame["values"].items()})
                values.update(frame["values"])
            # calls: the n of each open call, the first call first
            values["calls"] = " ".join(f["values"].get("n", "?") for f in reversed(after["frames"]) if f["name"] != "main")
            wrong = {k: cell(values.get(k)) for k, v in row.items()
                     if k not in NOT_VALUES and v != "" and cell(values.get(k)) != cell(v)}
            if after["out"] != printed:
                wrong["printed so far"] = after["out"]
            if "open" in row and len(after["frames"]) != row["open"]:
                wrong["open"] = str(len(after["frames"]))
            if "back" in row:  # work out the return line again, with the real values
                answer = comes_back((LABS / lab["file"]).read_text().split("\n")[row["line"] - 1], stops[i]["frames"][0]["values"], last_back)
                if answer != str(row["back"]):
                    wrong["back"] = answer
            if not wrong:
                last_back = row.get("back", last_back)
                at, found = i + 1, True
                break
            if not (number > 1 and "skip" in lab["steps"][number - 2]):
                bad.append(f"{where}, line {row['line']}: the real run has {wrong}")
                at, found = i + 1, True
                break
        if hits is not None:
            hits.append(at - 1)
        if not found:
            bad.append(f"{where}, line {row['line']}: this step never happens")
    if printed != real["out"]:
        bad.append(f"{lab['file']}: the table prints {printed!r}, the program prints {real['out']!r}")
    return bad


# -------------------------------------------------------------------- snippets

def indent(text: str, by: int = 4) -> str:
    return "\n".join((" " * by + line) if line.strip() else "" for line in text.split("\n"))


def show(text: str) -> str:
    """One line becomes inline code. More lines become a code block."""
    text = tidy(text)
    if "\n" not in text:
        return f"`` {text} ``" if "`" in text else f"`{text}`"
    return "\n\n" + indent(f"```text\n{text}\n```") + "\n"


def option_text(q: dict, option: str) -> str:
    option = str(option)
    plain = q["kind"] == "idea" or option.startswith(("Line ", "It ", "Nothing", "The ", "No ", "Yes", "They "))
    if q["kind"] == "same" and "\n" in option.strip():
        return "\n\n" + indent(f"```cpp\n{option.rstrip()}\n```") + "\n"
    return option if plain else show(option)


def question_md(q: dict, title: str) -> str:
    out = [f"**{title}** {q['ask']}", ""]
    if q.get("code"):
        numbers = ' linenums="1"' if q.get("line") else ""
        out += [f"```cpp{numbers}", q["code"].rstrip(), "```", ""]
    if q.get("stdin"):
        out += [f"The user types: `{q['stdin'].strip()}`", ""]
    out += [f"- **{letter}.** {option_text(q, o)}" for letter, o in zip(LETTERS, q["options"])]
    return "\n".join(out) + "\n"


def answer_md(q: dict, title: str, drawer: bool = True) -> str:
    right = q["options"][LETTERS.index(q["answer"])]
    short = f" {option_text(q, right)}" if "\n" not in tidy(right) else ""
    body = [f"**{q['answer']}.**{short}", "", q["why"].strip(), ""]
    body += [f"- **{letter}:** {q['wrong'][letter]}" for letter in LETTERS if letter in q["wrong"]]
    if q.get("fixed") and q["kind"] == "error":
        body += ["", "Fixed code:", "", "```cpp", q["fixed"].rstrip(), "```"]
    text = "\n".join(body)
    if drawer:
        return f'??? success "{title}"\n{indent(text)}\n'
    return f"**{title}** {text}\n"


def page_prefix(snippet: str) -> str:
    """The way from the page that shows this snippet to the site's first folder."""
    for page in (ROOT / "docs").rglob("*.md"):
        if page.parent != OUT and f'"_bank/{snippet}.md"' in page.read_text():
            parts = page.relative_to(ROOT / "docs").with_suffix("").parts
            return "../" * (len(parts) - (parts[-1] == "index"))
    return "../"


def video_md(src: str, label: str) -> str:
    return f"""<figure class="lab-media">
  <video class="lab-video" controls muted playsinline preload="metadata"
         poster="{src}-poster.png"
         aria-label="{label}">
    <source src="{src}.mp4" type="video/mp4">
  </video>
</figure>"""


def lab_extra(lab: dict, prefix: str) -> str:
    """The trace table and the debugger video, for labs that have them."""
    text = f"\n\n{lab['trace'].strip()}" if lab.get("trace") else ""
    if lab.get("video"):
        text += "\n\n" + video_md(f"{prefix}assets/{lab['video']['file']}", lab["video"]["label"])
    return text


def how_file(lab: dict) -> str:
    """loops/how-01-while for labs/01_loops/01_while.cpp"""
    folder, name = lab["file"].split("/")
    return f"{folder[3:]}/how-{Path(name).stem.replace('_', '-')}"


def steps_md(steps: list[dict], heads: dict) -> str:
    """The same table as in the video."""
    names, tests, backs = table_columns(steps), any("test" in row for row in steps), any("back" in row for row in steps)
    head = ["Line", *({**HEADS, **heads}.get(n, f"`{n}`") for n in names), *(["Test"] if tests else []), *(["Comes back"] if backs else []), "Prints"]
    rows = ["| " + " | ".join(head) + " |", "| " + " | ".join(["---"] * len(head)) + " |"]
    for row in steps:
        out = row.get("out", "").strip("\n").strip()
        prints = f"`{out}`" if out else ("new line" if "\n" in row.get("out", "") else "")
        cells = ["..." if "skip" in row else str(row["line"]), *(cell(row.get(n, "")) for n in names)]
        rows.append("| " + " | ".join([*cells, *([row.get("test", "")] if tests else []),
                                    *([str(row.get("back", ""))] if backs else []), prints]) + " |")
    return "\n".join(rows)


def how_md(lab: dict, prefix: str) -> str:
    """The closed "Watch how it works" drawer. It waits until the video is there."""
    if not lab.get("steps") or not (ASSETS / f"{how_file(lab)}.mp4").is_file():
        return ""
    name = Path(lab["file"]).stem
    return '??? example "Watch how it works"\n' + indent(
        video_md(f"{prefix}assets/{how_file(lab)}", f"Video: how {name} works, one line at a time")
        + "\n\nThe same steps in a table. Each row shows the boxes **after** that line.\n\n" + steps_md(lab["steps"], lab.get("heads", {}))) + "\n"


def on_screen(output: str, build: dict, typed: str) -> str:
    """What the screen looks like when he types the input himself."""
    prompt, answers = build.get("prompt"), iter(typed.split())
    if not prompt:
        return tidy(output)
    parts = output.split(prompt)
    return tidy(parts[0] + "".join(prompt + next(answers, "") + "\n" + part for part in parts[1:]))


def build_md(build: dict, prefix: str) -> str:
    name, bug, watch = build["file"], build["bug"], build["bug"]["watch"]
    text = (LABS / name).read_text()
    fixed = build_stages(text, build)["fixed"]
    done = [line + "  // fixed" if bug["replace"].strip() in line else line for line in fixed.rstrip().split("\n")]
    typed = build.get("stdin", "")
    out = [f"**Lab file:** `{name}`", "", "It must print this:", "", "```text", on_screen(build["output"], build, typed), "```", ""]
    if build.get("typing"):
        out += [build["typing"], ""]
    out += ["## 1. Run it", "", f"Open `{name}`. Press ++f5++.", "", "```cpp linenums=\"1\"", f'--8<-- "labs/{name}"', "```", "",
            build["first"], "",
            '??? note "I do not have this file"',
            f"    Open PowerShell. Type `cd C:\\cpp\\abd_study`, then `git pull`. Your own changes stay. "
            f"More help: [get new files]({prefix}start/setup/#get-new-files-later).", "",
            "## 2. Add three pieces", "", "Write each piece under its number. Press ++f5++ after each one.", ""]
    for n, piece in enumerate(build["pieces"], 1):
        out += [f"**Piece {n}.** {piece['task']}", "", f'??? tip "Hint for piece {n}"', indent(piece["hint"].strip()), ""]
    out += ["## 3. Find the bug", "", f"{bug['see']} Your pieces are fine. One line that **we** gave you is wrong.", "",
            f"1. Put a red dot on the line `{watch['line']}`.", f"2. Press ++f5++, then {watch.get('keys', '++f10++ again and again')}. {watch['do']}",
            f"3. {watch['ask']}", "4. Change one line. Run it again.", "",
            '??? bug "Show the bug and the fix"', indent("\n".join([
                f"**The bug:** {bug['why']}", "", "**Change this:**", "", f"```cpp\n{dedent(bug['find']).strip()}\n```", "",
                "**To this:**", "", f"```cpp\n{dedent(bug['replace']).strip()}\n```"])), "",
            "## 4. Check", "", build["check"], "", '??? success "Show the finished code"',
            indent("```cpp linenums=\"1\"\n" + "\n".join(done) + "\n```"), ""]
    video = f"{name.split('/')[0][3:]}/build"
    if (ASSETS / f"{video}.mp4").is_file():
        out += ['??? example "Stuck? Watch the full build"', indent(video_md(f"{prefix}assets/{video}", f"Video: {build['title']}, from start to end")), ""]
    return "\n".join(out)


def lab_md(lab: dict, prefix: str = "../") -> str:
    name = lab["file"]
    out = [f"**Lab file:** `{name}`", "", "```cpp linenums=\"1\"", f'--8<-- "labs/{name}"', "```", ""]
    if lab.get("bug"):
        bug = lab["bug"]
        wrong = bug["now"] if "now" in bug else "It does not compile." if bug.get("expect") == "compile" else (
            "It crashes or reads the wrong memory." if bug.get("expect") == "unsafe" else (
                "It never stops. Press ++shift+f5++ to stop it." if bug.get("expect") == "endless" else f"It prints {show(bug['output'])}"))
        out += ["1. **Read** the comment. What should it print?", "2. **Run** it with ++f5++. What is wrong?",
                "3. **Find** the bug and fix it.", "",
                '??? bug "Show the bug and the fix"', indent("\n".join([
                    f"**Now:** {wrong}", "", f"**The bug:** {bug['why']}", "",
                    "**Change this:**", "", f"```cpp\n{dedent(bug['fix']['find']).strip()}\n```", "", "**To this:**", "",
                    f"```cpp\n{dedent(bug['fix']['replace']).strip()}\n```", "", f"**Now it prints:** {show(lab['output'])}"])), ""]
        return "\n".join(out)
    watch = lab["watch"]
    out += ["1. **Predict** the output. Write it on paper.", "2. **Run** it with ++f5++. Were you right? Take 1 point.",
            f"3. **Watch** it: put a red dot on line {watch['line']}. Press ++f5++, then ++f10++ again and again. "
            f"Look at {watch['vars']} on the left.", "",
            '??? example "Show the real output"', indent(f"```text\n{tidy(lab['output'])}\n```\n\n{lab['why'].strip()}{lab_extra(lab, prefix)}"), "",
            *([how_md(lab, prefix)] if how_md(lab, prefix) else []),
            '!!! try-it "Change and observe"']
    rows = []
    for n, change in enumerate(lab["changes"], 1):
        rows += [f"**Change {n}.** Make `{change['find'].strip()}` into `{change['replace'].strip()}`", ""]
        if change.get("expect") in ("compile", "endless"):
            rows += ["**Careful:** this one breaks the program on purpose. " + (
                "Press ++shift+f5++ to stop it. " if change["expect"] == "endless" else "") + "Undo it with ++ctrl+z++.", ""]
        rows += ["My prediction: <span class=\"predict\">&nbsp;</span>", ""]
    out += [indent("\n".join(rows + ["Put the first code back after each change."])), ""]
    for n, change in enumerate(lab["changes"], 1):
        result = {"compile": "It does not compile.", "endless": "It never stops."}.get(change.get("expect", ""), "")
        result = result or f"```text\n{tidy(change['output'])}\n```"
        out += [f'??? example "Show change {n}"', indent(f"{result}\n\n{change['why'].strip()}"), ""]
    return "\n".join(out)


def write_snippets(labs: list[dict], questions: list[dict], builds: list[dict]) -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    for old in OUT.glob("*.md"):
        old.unlink()
    files: dict[str, str] = {}
    for lab in labs:
        name = "lab-" + Path(lab["file"]).stem.replace("_", "-") + "-" + lab["file"].split("/")[0][3:]
        files[name] = lab_md(lab, page_prefix(name))
    for build in builds:
        name = "build-" + build["file"].split("/")[0][3:]
        files[name] = build_md(build, page_prefix(name))
    for q in questions:
        if q["group"] == "lesson":
            files[q["id"]] = question_md(q, "Quick check.") + "\n" + answer_md(q, "Show the answer")
    for topic in ["warmup", *MAIN_TOPICS]:
        group = "warmup" if topic == "warmup" else "quiz"
        mine = [q for q in questions if q["topic"] == topic and q["group"] == group]
        if mine:
            files[f"quiz-{topic}"] = "\n---\n\n".join(
                f"### Question {n}\n\n" + question_md(q, "") .replace("**** ", "", 1) + "\n" + answer_md(q, "Show the answer")
                for n, q in enumerate(mine, 1))
    for mock in ("mock1", "mock2"):
        mine = [q for q in questions if q["group"] == mock]
        if not mine:
            continue
        files[f"{mock}-questions"] = "\n".join(
            f"### Question {n}\n\n" + question_md(q, "").replace("**** ", "", 1) for n, q in enumerate(mine, 1))
        files[f"{mock}-answers"] = "\n".join(
            answer_md(q, f"Answer {n}") for n, q in enumerate(mine, 1))
        key = ["| Questions | " + " | ".join(["1st", "2nd", "3rd", *(f"{n}th" for n in range(4, 11))]) + " |", "| --- " * 11 + "|"]
        for start in range(0, len(mine), 10):
            key.append(f"| **{start + 1} to {start + 10}** | " + " | ".join(q["answer"] for q in mine[start:start + 10]) + " |")
        files[f"{mock}-key"] = "\n".join(key) + "\n"
        rows = ["| Topic | Questions | My mistakes |", "| --- | --- | --- |"]
        for topic, (label, link) in TOPIC_LINKS.items():
            numbers = [str(n) for n, q in enumerate(mine, 1) if q["topic"] == topic]
            if numbers:
                rows.append(f"| [{label}](../{link}) | {', '.join(numbers)} | |")
        files[f"{mock}-review"] = "\n".join(rows) + "\n"
    for name, text in files.items():
        (OUT / f"{name}.md").write_text(text)
    return len(files)


# ------------------------------------------------------------------------ main

def load() -> tuple[list[dict], list[dict], list[dict]]:
    labs, builds = (yaml.safe_load((BANK / name).read_text()) if (BANK / name).is_file() else []
                    for name in ("labs.yaml", "builds.yaml"))
    questions = []
    for path in sorted(BANK.glob("*.yaml")):
        if path.name not in ("labs.yaml", "builds.yaml"):
            questions += yaml.safe_load(path.read_text()) or []
    return labs or [], questions, builds or []


def pool(fn, items) -> list[str]:
    with ThreadPoolExecutor(max_workers=6) as ex:
        return [msg for found in ex.map(fn, items) for msg in found]


def selftest() -> int:
    base = {"id": "T", "group": "quiz", "topic": "loops", "ask": "?", "why": "w", "answer": "A",
            "wrong": {"B": "b", "C": "c", "D": "d"}}
    good = {
        "output": {**base, "kind": "output", "code": "cout << 1 + 2;", "options": ["3", "12", "4", "1"]},
        "endless": {**base, "kind": "output", "expect": "endless", "code": "int i = 1; while (i > 0) { i = 1; }",
                    "options": ["It never stops", "1", "0", "2"]},
        "error": {**base, "kind": "error", "line": 1, "code": "int x = 1\ncout << x;", "fixed": "int x = 1;\ncout << x;",
                  "options": ["Line 1", "Line 2", "Line 3", "No error"]},
        "type": {**base, "kind": "type", "expr": "5 / 2.0", "options": ["double", "int", "char", "bool"]},
        "same": {**base, "kind": "same", "code": "cout << 6;", "options": ["cout << 2 * 3;", "cout << 5;", "cout << 7;", "cout << 8;"]},
        "gap": {**base, "kind": "same", "code": "cout << ____;", "goal": "9", "options": ["3 * 3", "3 + 3", "3 / 3", "3 - 3"]},
    }
    bad = {
        "wrong answer": {**good["output"], "answer": "B", "wrong": {"A": "a", "C": "c", "D": "d"}},
        "wrong type": {**good["type"], "expr": "5 / 2"},
        "unsafe code": {**base, "kind": "output", "code": "int a[2] = {1, 2}; int i = 2; cout << a[i];", "options": ["0", "1", "2", "3"]},
        "unset variable": {**base, "kind": "output", "code": "int x; cout << x;", "options": ["0", "1", "2", "3"]},
        "error that compiles": {**good["error"], "code": "int x = 1;\ncout << x;"},
        "two right options": {**good["same"], "options": ["cout << 2 * 3;", "cout << 3 + 3;", "cout << 7;", "cout << 8;"]},
        "code without proof": {**base, "kind": "idea", "code": "cout << 1;", "options": ["a", "b", "c", "d"]},
    }
    problems = [f"good '{k}' was rejected: {r}" for k, q in good.items() if (r := check_question(q))]
    problems += [f"bad '{k}' was accepted" for k, q in bad.items() if not check_question(q)]
    if not any("same question" in m for m in check_sets([{**good["output"], "id": "T1"}, {**good["output"], "id": "T2"}])):
        problems.append("a repeated question was accepted")
    global LABS
    keep = LABS
    with tempfile.TemporaryDirectory() as tmp:
        LABS = Path(tmp)
        (LABS / "t.cpp").write_text("// Idea\n#include <iostream>\nint main() { int i = 1; std::cout << i; }\n")
        lab = {"file": "t.cpp", "output": "1", "why": "w", "watch": {"line": 3, "has": "int i", "vars": "i"},
               "changes": [{"find": "i = 1", "replace": "i = 2", "output": "2", "why": "w"},
                           {"find": "i = 1", "replace": "i = ", "expect": "compile", "why": "w"}]}
        if r := check_lab(lab):
            problems.append(f"good lab was rejected: {r}")
        lab["changes"][0]["output"] = "3"
        if not check_lab(lab):
            problems.append("a wrong change result was accepted")
        (LABS / "build_t.cpp").write_text(
            "// Adds up\n#include <iostream>\nusing namespace std;\nint main() {\n    int sum = 1;\n    // 1. Add 2.\n"
            "    // 2. Add 3.\n    // 3. Print it.\n    return sum - sum;\n}\n")
        build = {"file": "build_t.cpp", "given": "", "output": "5", "pieces": [
                     {"code": "sum += 2;"}, {"code": "sum += 3;"}, {"code": "cout << sum;"}],
                 "bug": {"find": "sum = 1;", "replace": "sum = 0;", "output": "6", "watch": {"line": "int sum"}}}
        if r := check_build(build):
            problems.append(f"good build was rejected: {r}")
        bug, pieces = build["bug"], build["pieces"]
        bad_builds = {
            "wrong output": {**build, "output": "7"},
            "wrong bug output": {**build, "bug": {**bug, "output": "5"}},
            "bug that changes nothing": {**build, "output": "6", "bug": {**bug, "replace": "sum = 1 ;"}},
            "compiler warning": {**build, "pieces": [{"code": "sum += 2; int extra;"}, *pieces[1:]]},
            "too long": {**build, "pieces": [{"code": "sum += 2;" + "\nsum += 0;" * 40}, *pieces[1:]]},
        }
        problems += [f"bad build '{k}' was accepted" for k, b in bad_builds.items() if not check_build(b)]
    LABS = keep
    real = {"out": "1 ", "stops": [
        {"line": n, "out": o, "frames": [{"name": "main", "values": {"i": i}}]} for n, i, o in ((1, "9", ""), (2, "1", ""), (3, "1", "1 "))]}
    trace = {"file": "t", "steps": [{"line": 1, "i": 1}, {"line": 2, "test": "1 <= 5 true", "out": "1 "}]}
    if r := check_trace(trace, real):
        problems.append(f"good trace was rejected: {r}")
    bad_steps = {"value": {"line": 1, "i": 2}, "line": {"line": 7, "i": 1}, "test": {"line": 1, "i": 1, "test": "6 <= 5 true"},
                 "print": {"line": 1, "i": 1, "out": "2 "}}
    problems += [f"a trace with a wrong {k} was accepted" for k, row in bad_steps.items()
                 if not check_trace({**trace, "steps": [row, trace["steps"][1]]}, real)]
    print("\n".join(problems) or f"selftest passed: {len(good) + 3} good samples accepted, {len(bad) + 2 + len(bad_builds) + len(bad_steps)} bad ones rejected")
    return bool(problems)


def main() -> int:
    if "--selftest" in sys.argv:
        return selftest()
    only = [a for a in sys.argv[1:] if not a.startswith("--")]
    labs, questions, builds = load()
    run_labs = [l for l in labs if not only or l["file"].split("/")[0][3:] in only]
    if "--traces" in sys.argv:
        traced = [l for l in run_labs if l.get("steps")]
        problems = [msg for lab in traced for msg in check_trace(lab)]
        print("\n".join(problems + [f"checked {len(traced)} trace tables: {'FAILED' if problems else 'OK'}"]))
        return bool(problems)
    run_builds = [b for b in builds if not only or b["file"].split("/")[0][3:] in only]
    run_questions = [q for q in questions if not only or q["topic"] in only or q["group"] in only]
    problems = pool(check_lab, run_labs) + pool(check_build, run_builds) + pool(check_question, run_questions)
    if not problems:
        problems += check_sets(questions)
    print("\n".join(problems))
    groups = Counter(f"{q['topic']}/{q['group']}" for q in questions)
    print(f"checked {len(run_labs)} labs, {len(run_builds)} builds and {len(run_questions)} questions; bank has {len(questions)}: {dict(groups)}")
    if problems:
        print(f"FAILED: {len(problems)} problem(s). No snippets were written.")
        return 1
    if only:
        print("OK. Run without a topic name to write the snippets.")
        return 0
    print(f"OK. Wrote {write_snippets(labs, questions, builds)} snippets to docs/_bank")
    return 0


if __name__ == "__main__":
    sys.exit(main())
