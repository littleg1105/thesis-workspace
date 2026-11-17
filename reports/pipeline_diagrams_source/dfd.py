"""Small helper to draw data-flow diagrams as inline SVG on a fixed grid."""
import html


def esc(s):
    return html.escape(str(s), quote=True)


def tw(s, size, kind="sans"):
    """Conservative estimate of text width in px."""
    f = {"sans": 0.56, "bold": 0.61, "mono": 0.60}[kind]
    return len(s) * size * f


STYLE = {
    "body": ("tb", 11.5, "sans"),
    "muted": ("tb mu", 11.5, "sans"),
    "bold": ("tb b", 11.5, "bold"),
    "warn": ("tb wn", 11.5, "sans"),
    "mono": ("tm", 10.5, "mono"),
    "monomu": ("tm mu", 10.5, "mono"),
    "monob": ("tm b", 10.5, "mono"),
}

WARNINGS = []


class Fig:
    def __init__(self, fid, W, H, aria):
        self.fid, self.W, self.H, self.aria = fid, W, H, aria
        self.L = {"back": [], "arrows": [], "boxes": [], "labels": []}
        self.b = {}

    # ---------- text ----------
    def _t(self, x, y, s, cls, anchor="start"):
        a = "" if anchor == "start" else f' text-anchor="{anchor}"'
        return f'<text x="{x:g}" y="{y:g}" class="{cls}"{a}>{esc(s)}</text>'

    def text(self, x, y, s, kind="body", anchor="start", layer="labels"):
        cls, _, _ = STYLE[kind] if kind in STYLE else (kind, 0, 0)
        self.L[layer].append(self._t(x, y, s, cls, anchor))

    def body(self, x, y, lines, maxw, layer="boxes", step=15, ctx=""):
        for i, ln in enumerate(lines):
            s, k = ln if isinstance(ln, tuple) else (ln, "body")
            cls, size, wk = STYLE[k]
            est = tw(s, size, wk)
            if est > maxw + 0.5:
                WARNINGS.append(f"{self.fid}:{ctx}: '{s}' est {est:.0f} > {maxw:.0f}")
            self.L[layer].append(self._t(x, y + i * step, s, cls))

    # ---------- shapes ----------
    def proc(self, bid, x, y, w, h, num, title, lines, part, dashed=False):
        self.b[bid] = (x, y, w, h)
        B = self.L["boxes"]
        r, bh = 8, 26
        dc = " dash" if dashed else ""
        B.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" class="pbody"/>')
        B.append(
            f'<path d="M{x},{y+bh} V{y+r} Q{x},{y} {x+r},{y} H{x+w-r} '
            f'Q{x+w},{y} {x+w},{y+r} V{y+bh} Z" class="band band-{part}"/>'
        )
        B.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" class="p p-{part}{dc}"/>')
        nx = x + 10
        B.append(self._t(nx, y + 17.5, num, f"num n-{part}"))
        tx = nx + tw(num, 11, "mono") + 7
        B.append(self._t(tx, y + 17.5, title, "tt"))
        if tx + tw(title, 12.5, "bold") > x + w - 4:
            WARNINGS.append(f"{self.fid}:{bid}: title '{title}' too wide")
        need = bh + 17 + max(0, len(lines) - 1) * 15 + 9
        if need > h:
            WARNINGS.append(f"{self.fid}:{bid}: needs h {need} > {h}")
        self.body(x + 10, y + bh + 17, lines, w - 20, ctx=bid)

    def ext(self, bid, x, y, w, h, title, lines):
        self.b[bid] = (x, y, w, h)
        B = self.L["boxes"]
        B.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" class="e"/>')
        B.append(self._t(x + 10, y + 19, title, "tt"))
        if tw(title, 12.5, "bold") > w - 16:
            WARNINGS.append(f"{self.fid}:{bid}: title '{title}' too wide")
        self.body(x + 10, y + 19 + 16, lines, w - 20, ctx=bid)

    def store(self, bid, x, y, w, h, tag, title, lines):
        self.b[bid] = (x, y, w, h)
        B = self.L["boxes"]
        tg = 30
        B.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" class="stbg"/>')
        B.append(f'<rect x="{x}" y="{y}" width="{tg}" height="{h}" class="sttag"/>')
        B.append(f'<path d="M{x+w},{y} H{x} V{y+h} H{x+w}" class="st"/>')
        B.append(f'<line x1="{x+tg}" y1="{y}" x2="{x+tg}" y2="{y+h}" class="st"/>')
        B.append(self._t(x + tg / 2, y + h / 2 + 4, tag, "tm b", "middle"))
        block = 12 + len(lines) * 15
        ty = y + (h - block) / 2 + 11
        B.append(self._t(x + tg + 8, ty, title, "tt"))
        if tw(title, 12.5, "bold") > w - tg - 12:
            WARNINGS.append(f"{self.fid}:{bid}: title '{title}' too wide")
        self.body(x + tg + 8, ty + 15, lines, w - tg - 14, ctx=bid)

    def data(self, bid, x, y, w, h, title, lines):
        self.b[bid] = (x, y, w, h)
        B = self.L["boxes"]
        c = 11
        B.append(f'<path d="M{x},{y} H{x+w-c} L{x+w},{y+c} V{y+h} H{x} Z" class="d"/>')
        B.append(f'<path d="M{x+w-c},{y} V{y+c} H{x+w}" class="dfold"/>')
        B.append(self._t(x + 10, y + 19, title, "tt"))
        if tw(title, 12.5, "bold") > w - 16:
            WARNINGS.append(f"{self.fid}:{bid}: title '{title}' too wide")
        self.body(x + 10, y + 19 + 16, lines, w - 20, ctx=bid)

    def diamond(self, bid, cx, cy, w, h, lines):
        self.b[bid] = (cx - w / 2, cy - h / 2, w, h)
        B = self.L["boxes"]
        B.append(
            f'<polygon points="{cx},{cy-h/2} {cx+w/2},{cy} {cx},{cy+h/2} {cx-w/2},{cy}" class="dm"/>'
        )
        y0 = cy - (len(lines) - 1) * 7.5 + 4
        for i, s in enumerate(lines):
            B.append(self._t(cx, y0 + i * 15, s, "tb b", "middle"))

    def note(self, x, y, w, h, title, lines, kind="warn"):
        B = self.L["boxes"]
        B.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" class="nt nt-{kind}"/>')
        B.append(self._t(x + 10, y + 18, title, f"tt tw-{kind}"))
        self.body(x + 10, y + 18 + 16, lines, w - 20, ctx="note")

    def lane(self, x, y, w, h, title, lines, part):
        B = self.L["boxes"]
        B.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="5" class="lane lane-{part}"/>')
        B.append(self._t(x + 10, y + 19, title, "tt"))
        self.body(x + 10, y + 19 + 16, lines, w - 20, ctx="lane")

    def group(self, x, y, w, h, label=None):
        self.L["back"].append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" class="grp"/>')
        if label:
            lw = tw(label, 11, "sans") * 0.9 + 14
            self.L["back"].append(f'<rect x="{x+14}" y="{y-9}" width="{lw:g}" height="18" class="lbg solid"/>')
            self.L["back"].append(self._t(x + 21, y + 4, label, "tl b"))

    def raw(self, s, layer="boxes"):
        self.L[layer].append(s)

    # ---------- arrows ----------
    def arrow(self, pts, label=None, lp=None, anchor=None, dashed=False, both=False):
        d = "M" + " L".join(f"{x:g},{y:g}" for x, y in pts)
        cls = "ar dash" if dashed else "ar"
        ms = f' marker-start="url(#ah-{self.fid})"' if both else ""
        self.L["arrows"].append(f'<path d="{d}" class="{cls}" marker-end="url(#ah-{self.fid})"{ms}/>')
        if not label:
            return
        if lp is None:
            best, seg = -1, None
            for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
                ln = abs(x2 - x1) + abs(y2 - y1)
                if ln > best:
                    best, seg = ln, ((x1, y1), (x2, y2))
            (x1, y1), (x2, y2) = seg
            if y1 == y2:
                lp, anchor = ((x1 + x2) / 2, y1 - 6), anchor or "middle"
            else:
                lp, anchor = (x1 + 7, (y1 + y2) / 2 + 4), anchor or "start"
        anchor = anchor or "middle"
        w = tw(label, 10.5, "sans") + 8
        bx = {"middle": lp[0] - w / 2, "start": lp[0] - 4, "end": lp[0] - w + 4}[anchor]
        self.L["labels"].append(f'<rect x="{bx:g}" y="{lp[1]-11:g}" width="{w:g}" height="15" class="lbg"/>')
        self.L["labels"].append(self._t(lp[0], lp[1], label, "tl", anchor))

    # ---------- output ----------
    def svg(self):
        fid = self.fid
        defs = (
            f'<defs><marker id="ah-{fid}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" '
            f'markerHeight="8" orient="auto-start-reverse" markerUnits="userSpaceOnUse">'
            f'<path d="M0,0.8 L10,5 L0,9.2 z" class="ahf"/></marker></defs>'
        )
        inner = "".join(self.L["back"] + self.L["arrows"] + self.L["boxes"] + self.L["labels"])
        return (
            f'<svg viewBox="0 0 {self.W} {self.H}" class="dfd" role="img" aria-label="{esc(self.aria)}" '
            f'style="min-width:{int(self.W*0.86)}px">{defs}{inner}</svg>'
        )
