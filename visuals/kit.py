"""The one picture language of the guide.

    box    a variable              row    an array
    arrow  "goes to" / pointer     card   one function call
    table  a trace table

Every picture is black, grey and white only. Sizes are for a 720-wide drawing.
"""

from __future__ import annotations

from html import escape

INK, DARK, MID, SOFT, LINE, PALE = "#0F172A", "#1E293B", "#475569", "#64748B", "#CBD5E1", "#F8FAFC"
SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif"
MONO = "'SF Mono', SFMono-Regular, Menlo, Consolas, monospace"


class Picture:
    def __init__(self, height: int, width: int = 720):
        self.w, self.h, self.parts = width, height, []

    # ------------------------------------------------------------- basic parts
    def text(self, x, y, value, size=15, weight=500, fill=INK, mono=False, anchor="middle"):
        """y is the middle of the text."""
        self.parts.append(
            f'<text x="{x}" y="{y + size * 0.35:.1f}" font-family="{MONO if mono else SANS}" font-size="{size}" '
            f'font-weight="{weight}" fill="{fill}" text-anchor="{anchor}" xml:space="preserve">{escape(str(value))}</text>')

    def rect(self, x, y, w, h, style="normal", rx=10):
        look = {
            "focal": f'fill="{PALE}" stroke="{INK}" stroke-width="2.4"',
            "normal": f'fill="#FFFFFF" stroke="{DARK}" stroke-width="1.5"',
            "quiet": f'fill="{PALE}" stroke="{LINE}" stroke-width="1.4"',
            "dashed": f'fill="{PALE}" stroke="{SOFT}" stroke-width="1.5" stroke-dasharray="6 4"',
            "ink": f'fill="{INK}" stroke="{INK}" stroke-width="1.5"',
        }[style]
        self.parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" {look}/>')

    def arrow(self, *points, dashed=False, strong=False):
        """A line through the points, with an open arrowhead at the last one."""
        (x0, y0), (x1, y1) = points[-2], points[-1]
        color, width = (INK, 2.2) if strong else (MID, 1.6)
        dx, dy = (x1 > x0) - (x1 < x0), (y1 > y0) - (y1 < y0)
        head = (f"M {x1 - 7 * dx} {y1 - 5} L {x1} {y1} L {x1 - 7 * dx} {y1 + 5}" if dx else
                f"M {x1 - 5} {y1 - 7 * dy} L {x1} {y1} L {x1 + 5} {y1 - 7 * dy}")
        path = "M " + " L ".join(f"{x} {y}" for x, y in points)
        dash = ' stroke-dasharray="6 4"' if dashed else ""
        base = f'fill="none" stroke="{color}" stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round"'
        self.parts.append(f'<path d="{path}" {base}{dash}/><path d="{head}" {base}/>')

    def pill(self, x, y, label, dark=False, size=12.5):
        w = len(label) * size * 0.6 + 20
        self.parts.append(f'<rect x="{x - w / 2:.1f}" y="{y - 12}" width="{w:.1f}" height="24" rx="12" '
                          f'fill="{INK if dark else "#FFFFFF"}" stroke="{INK if dark else SOFT}" stroke-width="1.3"/>')
        self.text(x, y, label, size, 600, "#FFFFFF" if dark else DARK)

    # -------------------------------------------------------- the five shapes
    def box(self, x, y, name, value, w=84, h=62, style="normal", old=None):
        """A variable: its name on top, its value inside. `old` is crossed out."""
        self.text(x + w / 2, y - 15, name, 16, 600, mono=True)
        self.rect(x, y, w, h, style)
        if old is None:
            self.text(x + w / 2, y + h / 2, value, 24, 700, mono=True)
        else:
            self.text(x + w * 0.29, y + h / 2, old, 18, 500, SOFT, mono=True)
            half = len(str(old)) * 5.5 + 5
            mid = x + w * 0.29
            self.parts.append(f'<path d="M {mid - half} {y + h / 2 + 9} L {mid + half} {y + h / 2 - 9}" stroke="{SOFT}" stroke-width="2" stroke-linecap="round"/>')
            self.text(x + w * 0.68, y + h / 2, value, 24, 700, mono=True)

    def row(self, x, y, values, name=None, w=66, h=56, focus=(), index=True, styles=None):
        """An array: boxes that touch, with the index under each one."""
        if name:
            self.text(x - 14, y + h / 2, name, 16, 600, mono=True, anchor="end")
        for i, value in enumerate(values):
            self.rect(x + i * w, y, w, h, (styles or {}).get(i, "normal"), rx=4)
            self.text(x + i * w + w / 2, y + h / 2, value, 21, 700, mono=True)
            if index:
                self.text(x + i * w + w / 2, y + h + 17, i, 13, 500, SOFT, mono=True)
        for i in focus:
            self.rect(x + i * w, y, w, h, "focal", rx=4)
            self.text(x + i * w + w / 2, y + h / 2, values[i], 21, 700, mono=True)

    def card(self, x, y, title, lines=(), w=190, h=None, style="normal"):
        """One function call: the call on top, its own variables below."""
        h = h or 44 + 24 * len(lines)
        self.rect(x, y, w, h, style)
        self.text(x + w / 2, y + 22, title, 16, 700, mono=True)
        for i, line in enumerate(lines):
            self.text(x + w / 2, y + 48 + 24 * i, line, 14, 500, MID, mono=True)

    def table(self, x, y, heads, rows, widths, row_h=38, focus=None):
        """A trace table: one row for each step."""
        total = sum(widths)
        self.rect(x, y, total, row_h * (len(rows) + 1), "normal", rx=8)
        cx = x
        for head, w in zip(heads, widths):
            self.text(cx + w / 2, y + row_h / 2, head, 14, 700, MID)
            cx += w
        for r, row in enumerate(rows, 1):
            top = y + r * row_h
            self.parts.append(f'<path d="M {x} {top} H {x + total}" stroke="{LINE if r > 1 else DARK}" stroke-width="1.3"/>')
        cx = x
        for w in widths[:-1]:
            cx += w
            self.parts.append(f'<path d="M {cx} {y} V {y + row_h * (len(rows) + 1)}" stroke="{LINE}" stroke-width="1.3"/>')
        if focus is not None:
            self.rect(x, y + (focus + 1) * row_h, total, row_h, "focal", rx=4)
        for r, row in enumerate(rows, 1):
            cx = x
            for value, w in zip(row, widths):
                self.text(cx + w / 2, y + r * row_h + row_h / 2, value, 16, 600, mono=True)
                cx += w

    def svg(self) -> str:
        return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.w}" height="{self.h}" viewBox="0 0 {self.w} {self.h}">'
                f'<rect x="2" y="2" width="{self.w - 4}" height="{self.h - 4}" rx="16" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1.25"/>'
                + "".join(self.parts) + "</svg>")
