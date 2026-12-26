"""Step through one lab with the Mac debugger and print every stop as JSON.

check.py --traces runs this file with Apple's Python, because the debugger
module works only there. Each stop has the line that runs next, the open calls,
the values, and the text printed so far.
"""

import json
import subprocess
import sys

sys.path.insert(0, subprocess.check_output(["lldb", "-P"], text=True).strip())
import lldb  # noqa: E402

exe, source, printed, limit = sys.argv[1], sys.argv[2], sys.argv[3], 400


def plain(value, places):
    """A value as he would write it in a trace table."""
    kind = value.GetType()
    if kind.IsReferenceType():
        return plain(value.Dereference(), places)
    if kind.IsPointerType():
        return places.get(value.GetValueAsUnsigned(), "?")
    if kind.IsArrayType():
        return [plain(value.GetChildAtIndex(i), places) for i in range(value.GetNumChildren())]
    if kind.GetBasicType() in (lldb.eBasicTypeChar, lldb.eBasicTypeSignedChar):
        number = value.GetValueAsUnsigned() & 0xFF  # an empty box can hold anything
        return "\\0" if number == 0 else chr(number)
    text = value.GetValue()
    if kind.GetBasicType() in (lldb.eBasicTypeDouble, lldb.eBasicTypeFloat):
        return f"{float(text):g}"
    return text


def note_places(value, name, places):
    """Remember which box is at which address, so a pointer can be shown as a name."""
    kind = value.GetType()
    if kind.IsReferenceType() or kind.IsPointerType():
        return
    if kind.IsArrayType():
        for i in range(value.GetNumChildren()):
            note_places(value.GetChildAtIndex(i), f"{name}[{i}]", places)
        return
    places.setdefault(value.GetLoadAddress(), name)


def own_values(frame, in_scope):
    """Only the variables written in this lab, not the ones from the C++ library."""
    return [v for v in frame.GetVariables(True, True, True, in_scope)
            if v.GetDeclaration().GetFileSpec().GetFilename() == source]


debugger = lldb.SBDebugger.Create()
debugger.SetAsync(False)
target = debugger.CreateTarget(exe)
target.BreakpointCreateByName("main")
info = lldb.SBLaunchInfo(None)
info.AddOpenFileAction(1, printed, False, True)
error = lldb.SBError()
process = target.Launch(info, error)
if not error.Success():
    sys.exit(f"the debugger could not start the program: {error}")

stops = []
while process.GetState() == lldb.eStateStopped and len(stops) < limit:
    thread = process.GetSelectedThread()
    top = thread.GetFrameAtIndex(0)
    mine = [f for f in thread if f.GetLineEntry().GetFileSpec().GetFilename() == source]
    if not mine:  # main has ended
        break
    if top.GetLineEntry().GetFileSpec().GetFilename() != source:
        thread.StepOut()
        continue
    places = {}
    for frame in mine:
        for value in own_values(frame, False):
            note_places(value, value.GetName(), places)
    frames = []
    for frame in mine:
        values = {}
        # Boxes still in use win over old boxes with the same name.
        for in_scope in (True, False):
            for value in own_values(frame, in_scope):
                values.setdefault(value.GetName().lstrip(":"), plain(value, places))
                box = value.Dereference() if value.GetType().IsPointerType() else None
                if box and box.GetValue():  # *p is the box that p points to
                    values.setdefault("*" + value.GetName(), plain(box, places))
        frames.append({"name": frame.GetFunctionName().split("(")[0], "values": values})
    with open(printed, "rb") as out:
        text = out.read().decode()
    stops.append({"line": top.GetLineEntry().GetLine(), "frames": frames, "out": text})
    thread.StepInto()
process.Kill()
with open(printed, "rb") as out:
    print(json.dumps({"stops": stops, "out": out.read().decode()}))
