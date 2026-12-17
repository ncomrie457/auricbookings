"""Drawing kit for the Auric Movement coloring books.

Everything is plain SVG built from Python strings. Shapes that make up one
part of a figure (an arm and its hand, a shirt and its sleeves) are drawn as a
"layer": first every shape a little larger in black, then every shape at its
true size in white. The white covers the inside, so the black is left only as
one clean outline around the whole part, with no lines where the shapes
overlap. That keeps the pictures bold and easy to color.
"""
import math

INK = "#1a1a1a"
LW = 4.6          # main outline width (in scene units)
THIN = 3.0        # detail lines


# ---------------------------------------------------------------- geometry
def add(a, b): return (a[0] + b[0], a[1] + b[1])
def sub(a, b): return (a[0] - b[0], a[1] - b[1])
def mul(a, k): return (a[0] * k, a[1] * k)
def length(a): return math.hypot(a[0], a[1])
def norm(a):
    l = length(a) or 1
    return (a[0] / l, a[1] / l)
def perp(a): return (-a[1], a[0])
def lerp(a, b, t): return (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)
def rot(p, deg, c=(0, 0)):
    r = math.radians(deg)
    x, y = p[0] - c[0], p[1] - c[1]
    return (c[0] + x * math.cos(r) - y * math.sin(r), c[1] + x * math.sin(r) + y * math.cos(r))
def polar(c, r, deg):
    a = math.radians(deg)
    return (c[0] + r * math.cos(a), c[1] + r * math.sin(a))
def f(n): return f"{n:.1f}".rstrip("0").rstrip(".")
def P(p): return f"{f(p[0])},{f(p[1])}"


def rounded_path(pts, r=10):
    """Closed path through pts with corners softened by quadratic curves."""
    n = len(pts)
    d = []
    for i in range(n):
        p0, p1, p2 = pts[i - 1], pts[i], pts[(i + 1) % n]
        a = norm(sub(p0, p1)); b = norm(sub(p2, p1))
        ra = min(r, length(sub(p0, p1)) / 2); rb = min(r, length(sub(p2, p1)) / 2)
        s = add(p1, mul(a, ra)); e = add(p1, mul(b, rb))
        d.append(("M" if i == 0 else "L") + P(s) + " Q" + P(p1) + " " + P(e))
    return " ".join(d) + " Z"


def smooth_path(pts, closed=False, k=0.22):
    """Catmull-Rom style smooth curve through points."""
    n = len(pts)
    if n < 2:
        return ""
    d = "M" + P(pts[0])
    rng = range(n if closed else n - 1)
    for i in rng:
        p0 = pts[i - 1] if (i > 0 or closed) else pts[i]
        p1 = pts[i]
        p2 = pts[(i + 1) % n]
        p3 = pts[(i + 2) % n] if (i + 2 < n or closed) else p2
        c1 = add(p1, mul(sub(p2, p0), k))
        c2 = sub(p2, mul(sub(p3, p1), k))
        d += " C" + P(c1) + " " + P(c2) + " " + P(p2)
    return d + (" Z" if closed else "")


# ---------------------------------------------------------------- svg bits
def line(d, w=LW, extra=""):
    return f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{f(w)}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'

def shape(d, w=LW, fill="#fff"):
    return f'<path d="{d}" fill="{fill}" stroke="{INK}" stroke-width="{f(w)}" stroke-linecap="round" stroke-linejoin="round"/>'

def circle(c, r, w=LW, fill="#fff"):
    return f'<circle cx="{f(c[0])}" cy="{f(c[1])}" r="{f(r)}" fill="{fill}" stroke="{INK}" stroke-width="{f(w)}"/>'

def ellipse(c, rx, ry, w=LW, fill="#fff", angle=0):
    t = f' transform="rotate({f(angle)} {f(c[0])} {f(c[1])})"' if angle else ""
    return f'<ellipse cx="{f(c[0])}" cy="{f(c[1])}" rx="{f(rx)}" ry="{f(ry)}" fill="{fill}" stroke="{INK}" stroke-width="{f(w)}"{t}/>'

def dot(c, r=3.2):
    return f'<circle cx="{f(c[0])}" cy="{f(c[1])}" r="{f(r)}" fill="{INK}"/>'

def text(c, s, size=40, weight=700, family="Fredoka", anchor="middle", fill="#fff", stroke=INK, w=3.2, extra=""):
    return (f'<text x="{f(c[0])}" y="{f(c[1])}" font-family="{family}" font-weight="{weight}" font-size="{f(size)}" '
            f'text-anchor="{anchor}" dominant-baseline="central" fill="{fill}" stroke="{stroke}" stroke-width="{f(w)}" '
            f'paint-order="stroke" stroke-linejoin="round" {extra}>{s}</text>')

def arc(c, r, a0, a1, w=LW):
    p0 = polar(c, r, a0); p1 = polar(c, r, a1)
    large = 1 if abs(a1 - a0) > 180 else 0
    sweep = 1 if a1 > a0 else 0
    return line(f"M{P(p0)} A{f(r)},{f(r)} 0 {large} {sweep} {P(p1)}", w)

def g(content, tr=""):
    return f'<g transform="{tr}">{content}</g>' if tr else f"<g>{content}</g>"

def svg(content, w, h, cls="art"):
    return f'<svg class="{cls}" viewBox="0 0 {f(w)} {f(h)}" xmlns="http://www.w3.org/2000/svg">{content}</svg>'


# ------------------------------------------------------------ union layers
class Layer:
    """Shapes drawn as one outlined silhouette."""
    def __init__(self, lw=LW):
        self.items = []
        self.details = []
        self.lw = lw

    def tube(self, pts, width):
        self.items.append(("tube", pts, width)); return self

    def circ(self, c, r):
        self.items.append(("circ", c, r)); return self

    def path(self, d):
        self.items.append(("path", d)); return self

    def ell(self, c, rx, ry, angle=0):
        self.items.append(("ell", c, rx, ry, angle)); return self

    def detail(self, s):
        self.details.append(s); return self

    def _draw(self, color, grow):
        out = []
        for it in self.items:
            if it[0] == "tube":
                d = "M" + " L".join(P(p) for p in it[1])
                out.append(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{f(it[2] + grow * 2)}" stroke-linecap="round" stroke-linejoin="round"/>')
            elif it[0] == "circ":
                out.append(f'<circle cx="{f(it[1][0])}" cy="{f(it[1][1])}" r="{f(it[2] + grow)}" fill="{color}"/>')
            elif it[0] == "ell":
                c, rx, ry, a = it[1], it[2], it[3], it[4]
                t = f' transform="rotate({f(a)} {f(c[0])} {f(c[1])})"' if a else ""
                out.append(f'<ellipse cx="{f(c[0])}" cy="{f(c[1])}" rx="{f(rx + grow)}" ry="{f(ry + grow)}" fill="{color}"{t}/>')
            elif it[0] == "path":
                sw = f' stroke="{color}" stroke-width="{f(grow * 2)}" stroke-linejoin="round"' if grow else ""
                out.append(f'<path d="{it[1]}" fill="{color}"{sw}/>')
        return "".join(out)

    def svg(self):
        return self._draw(INK, self.lw) + self._draw("#fff", 0) + "".join(self.details)


# ------------------------------------------------------------------ people
SKIN_ARM = 17
SKIN_LEG = 21

def head(c, r=38, hair="short", face="smile", angle=0, extras=(), eyes="open", nose=False):
    """A round head. hair: short, puffs, braids, bun, wrap, bald, curly, pony, none."""
    back = []   # drawn behind the head circle
    front = []  # drawn over the head
    x, y = 0, 0
    if hair == "puffs":
        for s in (-1, 1):
            pc = (s * r * 0.86, -r * 0.92)
            back.append(circle(pc, r * 0.56))
            back.append(arc(pc, r * 0.3, 200 if s < 0 else -20, 300 if s < 0 else 80, THIN))
        front.append(shape(f"M{P((-r*0.98, -r*0.05))} Q{P((-r*0.9, -r*1.12))} {P((0, -r*1.06))} Q{P((r*0.9, -r*1.12))} {P((r*0.98, -r*0.05))} Q{P((r*0.55, -r*0.6))} {P((0, -r*0.55))} Q{P((-r*0.55, -r*0.6))} {P((-r*0.98, -r*0.05))} Z"))
        front.append(line(f"M{P((0, -r*1.02))} L{P((0, -r*0.62))}", THIN))
    elif hair == "short":
        bumps = []
        n = 9
        for i in range(n + 1):
            a = 180 + 180 * i / n
            bumps.append(polar((0, 0), r * 1.08, a))
        d = f"M{P((-r*1.0, r*0.05))} "
        for i in range(n):
            a0 = 180 + 180 * i / n; a1 = 180 + 180 * (i + 1) / n
            p1 = polar((0, 0), r * 1.08, a1)
            mid = polar((0, 0), r * 1.2, (a0 + a1) / 2)
            d += f"Q{P(mid)} {P(p1)} "
        d += f"L{P((r*1.0, r*0.05))} Q{P((r*0.8, -r*0.5))} {P((0, -r*0.6))} Q{P((-r*0.8, -r*0.5))} {P((-r*1.0, r*0.05))} Z"
        front.append(shape(d))
    elif hair == "curly":
        blobs = [(-r*0.95, -r*0.25), (-r*0.75, -r*0.8), (-r*0.25, -r*1.08), (r*0.3, -r*1.08), (r*0.78, -r*0.78), (r*0.97, -r*0.25)]
        L = Layer()
        for b in blobs:
            L.circ(b, r * 0.42)
        L.path(f"M{P((-r*0.98, 0))} Q{P((0, -r*1.4))} {P((r*0.98, 0))} Z")
        back.append(L.svg())
        front.append(shape(f"M{P((-r*0.98, -r*0.05))} Q{P((-r*0.8, -r*1.05))} {P((0, -r*1.02))} Q{P((r*0.8, -r*1.05))} {P((r*0.98, -r*0.05))} Q{P((r*0.5, -r*0.62))} {P((0, -r*0.5))} Q{P((-r*0.5, -r*0.62))} {P((-r*0.98, -r*0.05))} Z"))
    elif hair == "braids":
        for s in (-1, 1):
            L = Layer()
            pts = [(s * r * 0.9, -r * 0.1), (s * r * 1.12, r * 0.5), (s * r * 1.18, r * 1.1)]
            L.tube(pts, r * 0.34)
            for i in range(3):
                pc = lerp(pts[1], pts[2], 0.1 + i * 0.4)
                L.detail(line(f"M{P(add(pc, (-r*0.16, -r*0.05)))} Q{P(add(pc, (0, r*0.1)))} {P(add(pc, (r*0.16, -r*0.05)))}", THIN))
            back.append(L.svg())
            back.append(circle((s * r * 1.18, r * 1.32), r * 0.12))
        front.append(shape(f"M{P((-r*1.0, r*0.05))} Q{P((-r*0.95, -r*1.12))} {P((0, -r*1.08))} Q{P((r*0.95, -r*1.12))} {P((r*1.0, r*0.05))} Q{P((r*0.6, -r*0.55))} {P((0, -r*0.52))} Q{P((-r*0.6, -r*0.55))} {P((-r*1.0, r*0.05))} Z"))
        front.append(line(f"M{P((0, -r*1.05))} L{P((0, -r*0.55))}", THIN))
    elif hair == "pony":
        L = Layer()
        L.tube([(r * 0.75, -r * 0.7), (r * 1.2, -r * 0.35), (r * 1.3, r * 0.45)], r * 0.4)
        back.append(L.svg())
        front.append(shape(f"M{P((-r*1.0, r*0.05))} Q{P((-r*0.95, -r*1.12))} {P((0, -r*1.08))} Q{P((r*0.95, -r*1.12))} {P((r*1.0, r*0.05))} Q{P((r*0.6, -r*0.55))} {P((-r*0.1, -r*0.48))} Q{P((-r*0.7, -r*0.58))} {P((-r*1.0, r*0.05))} Z"))
        front.append(circle((r * 0.9, -r * 0.62), r * 0.14))
    elif hair == "bun":
        back.append(circle((0, -r * 1.12), r * 0.42))
        back.append(arc((0, -r * 1.12), r * 0.22, 200, 330, THIN))
        front.append(shape(f"M{P((-r*1.0, r*0.05))} Q{P((-r*0.95, -r*1.12))} {P((0, -r*1.06))} Q{P((r*0.95, -r*1.12))} {P((r*1.0, r*0.05))} Q{P((r*0.75, -r*0.5))} {P((0, -r*0.6))} Q{P((-r*0.75, -r*0.5))} {P((-r*1.0, r*0.05))} Z"))
        front.append(line(f"M{P((-r*0.55, -r*0.72))} Q{P((-r*0.2, -r*0.92))} {P((0, -r*0.98))}", THIN))
        front.append(line(f"M{P((r*0.55, -r*0.72))} Q{P((r*0.2, -r*0.92))} {P((0, -r*0.98))}", THIN))
    elif hair == "wrap":
        d = (f"M{P((-r*1.05, -r*0.2))} Q{P((-r*1.15, -r*1.35))} {P((-r*0.1, -r*1.4))} "
             f"Q{P((r*0.6, -r*1.75))} {P((r*0.95, -r*1.25))} Q{P((r*1.2, -r*0.8))} {P((r*1.05, -r*0.2))} "
             f"Q{P((0, -r*0.62))} {P((-r*1.05, -r*0.2))} Z")
        front.append(shape(d))
        front.append(line(f"M{P((-r*0.8, -r*0.55))} Q{P((-r*0.1, -r*1.2))} {P((r*0.75, -r*0.95))}", THIN))
        front.append(line(f"M{P((-r*0.5, -r*1.05))} Q{P((r*0.1, -r*1.35))} {P((r*0.6, -r*1.45))}", THIN))
        front.append(shape(f"M{P((r*0.55, -r*1.45))} q{f(r*0.35)},{f(-r*0.4)} {f(r*0.6)},{f(-r*0.1)} q{f(-r*0.2)},{f(r*0.3)} {f(-r*0.6)},{f(r*0.1)} Z", THIN))
    elif hair == "cap":
        front.append(shape(f"M{P((-r*1.02, -r*0.12))} Q{P((-r*1.0, -r*1.1))} {P((0, -r*1.1))} Q{P((r*1.0, -r*1.1))} {P((r*1.02, -r*0.12))} Z"))
        front.append(shape(f"M{P((r*0.2, -r*0.2))} Q{P((r*1.2, -r*0.36))} {P((r*1.62, -r*0.02))} Q{P((r*1.1, r*0.12))} {P((-r*0.2, -r*0.02))} Z"))
        front.append(circle((0, -r * 1.1), r * 0.1, THIN))
        front.append(line(f"M{P((0, -r*1.0))} Q{P((-r*0.3, -r*0.5))} {P((-r*0.25, -r*0.12))}", 2.4))
    elif hair == "back":
        # back of the head: hair covers almost all of it, only the nape shows
        p0 = polar((0, 0), r * 1.06, 150); p1 = polar((0, 0), r * 1.06, 30)
        d = f"M{P(p0)} A{f(r*1.06)},{f(r*1.06)} 0 1 1 {P(p1)} Q{P((r*0.55, r*0.78))} {P((r*0.2, r*0.6))} Q{P((0, r*0.75))} {P((-r*0.2, r*0.6))} Q{P((-r*0.55, r*0.78))} {P(p0)} Z"
        front.append(shape(d))
        for cx, cy in ((-r*0.45, -r*0.5), (r*0.1, -r*0.7), (r*0.5, -r*0.25), (-r*0.6, r*0.05), (0, -r*0.1), (-r*0.15, r*0.35), (r*0.4, r*0.25)):
            front.append(arc((cx, cy), r * 0.13, 180, 330, 2.4))
    elif hair == "bald":
        front.append(line(f"M{P((-r*0.98, -r*0.15))} Q{P((-r*1.02, -r*0.55))} {P((-r*0.72, -r*0.6))}", THIN))
        front.append(line(f"M{P((r*0.98, -r*0.15))} Q{P((r*1.02, -r*0.55))} {P((r*0.72, -r*0.6))}", THIN))
        for s in (-1, 1):
            back.append(shape(f"M{P((s*r*0.92, -r*0.62))} q{f(s*r*0.25)},{f(r*0.1)} {f(s*r*0.16)},{f(r*0.55)} q{f(-s*r*0.15)},{f(-r*0.1)} {f(-s*r*0.16)},{f(-r*0.55)} Z", THIN))

    # ears for short hair / bald
    ears = ""
    if hair in ("short", "bald", "curly", "cap", "back"):
        ears = circle((-r * 0.98, r * 0.12), r * 0.2) + circle((r * 0.98, r * 0.12), r * 0.2)

    fc = []
    ey = r * 0.08
    ex = r * 0.36
    if eyes == "open":
        fc.append(ellipse((-ex, ey), r * 0.085, r * 0.12, 0, INK))
        fc.append(ellipse((ex, ey), r * 0.085, r * 0.12, 0, INK))
        fc.append(dot((-ex + r * 0.03, ey - r * 0.04), r * 0.03).replace(INK, "#fff"))
        fc.append(dot((ex + r * 0.03, ey - r * 0.04), r * 0.03).replace(INK, "#fff"))
    elif eyes == "closed":
        fc.append(arc((-ex, ey - r * 0.02), r * 0.13, 20, 160, THIN))
        fc.append(arc((ex, ey - r * 0.02), r * 0.13, 20, 160, THIN))
    elif eyes == "happy":
        fc.append(arc((-ex, ey + r * 0.06), r * 0.13, 200, 340, THIN))
        fc.append(arc((ex, ey + r * 0.06), r * 0.13, 200, 340, THIN))
    if nose:
        fc.append(line(f"M{P((-r*0.08, r*0.3))} Q{P((0, r*0.38))} {P((r*0.08, r*0.3))}", 2.6))
        fc.append(arc((0, r * 0.36), r * 0.26, 30, 150, THIN) if face == "smile" else "")
        face = "none"
    if face == "smile":
        fc.append(arc((0, r * 0.26), r * 0.28, 25, 155, THIN))
    elif face == "grin":
        fc.append(shape(f"M{P((-r*0.3, r*0.32))} Q{P((0, r*0.32))} {P((r*0.3, r*0.32))} Q{P((r*0.24, r*0.72))} {P((0, r*0.72))} Q{P((-r*0.24, r*0.72))} {P((-r*0.3, r*0.32))} Z", THIN))
    elif face == "calm":
        fc.append(arc((0, r * 0.3), r * 0.18, 30, 150, THIN))
    elif face == "oh":
        fc.append(ellipse((0, r * 0.5), r * 0.12, r * 0.16, THIN))

    ex_svg = []
    for e in extras:
        if e == "glasses":
            ex_svg.append(f'<circle cx="{f(-ex)}" cy="{f(ey)}" r="{f(r*0.24)}" fill="none" stroke="{INK}" stroke-width="{THIN}"/>')
            ex_svg.append(f'<circle cx="{f(ex)}" cy="{f(ey)}" r="{f(r*0.24)}" fill="none" stroke="{INK}" stroke-width="{THIN}"/>')
            ex_svg.append(line(f"M{P((-ex + r*0.24, ey))} Q{P((0, ey - r*0.1))} {P((ex - r*0.24, ey))}", THIN))
        if e == "mustache":
            ex_svg.append(shape(f"M{P((0, r*0.28))} Q{P((-r*0.3, r*0.12))} {P((-r*0.42, r*0.38))} Q{P((-r*0.18, r*0.36))} {P((0, r*0.34))} Q{P((r*0.18, r*0.36))} {P((r*0.42, r*0.38))} Q{P((r*0.3, r*0.12))} {P((0, r*0.28))} Z", THIN))
        if e == "beard":
            ex_svg.append(shape(f"M{P((-r*0.92, r*0.25))} Q{P((-r*0.75, r*1.15))} {P((0, r*1.15))} Q{P((r*0.75, r*1.15))} {P((r*0.92, r*0.25))} Q{P((r*0.6, r*0.62))} {P((0, r*0.62))} Q{P((-r*0.6, r*0.62))} {P((-r*0.92, r*0.25))} Z", THIN))
        if e == "earrings":
            ex_svg.append(circle((-r * 0.98, r * 0.45), r * 0.12, THIN))
            ex_svg.append(circle((r * 0.98, r * 0.45), r * 0.12, THIN))
        if e == "headband":
            ex_svg.append(shape(f"M{P((-r*0.98, -r*0.25))} Q{P((0, -r*0.85))} {P((r*0.98, -r*0.25))} L{P((r*0.96, -r*0.45))} Q{P((0, -r*1.06))} {P((-r*0.96, -r*0.45))} Z", THIN))
        if e == "bow":
            bc = (r * 0.55, -r * 0.95)
            ex_svg.append(shape(f"M{P(bc)} l{f(r*0.3)},{f(-r*0.22)} l0,{f(r*0.44)} Z M{P(bc)} l{f(-r*0.3)},{f(-r*0.22)} l0,{f(r*0.44)} Z", THIN))
            ex_svg.append(circle(bc, r * 0.08, THIN))

    body = ("".join(back) + ears + circle((0, 0), r) + "".join(front) + "".join(fc) + "".join(ex_svg)
            + ("".join(fc) if "beard" in extras else ""))
    return g(body, f"translate({f(c[0])} {f(c[1])}) rotate({f(angle)})")


def kid(j, hair="short", face="smile", eyes="open", outfit="tee", extras=(), head_r=38,
        front_arms=(), jersey=None, shoes="shoes", socks=False, head_angle=None, layers_order=None, prop=None,
        far_arm=None, far_leg=None, nose=False, hand_r=11.5):
    """Draw a child from joint positions.

    j = dict(neck=, hip=, arms=[[shoulder, elbow, hand], [...]], legs=[[hip, knee, foot], [...]])
    front_arms: indexes of arms drawn in front of the shirt.
    outfit: tee (tee + shorts), dress, tee_pants, jersey.
    """
    neck, hip = j["neck"], j["hip"]
    u = norm(sub(hip, neck))
    v = perp(u)
    sw, hw = 27, 24
    out = []

    def arm_layer(arm):
        L = Layer()
        L.tube(arm, SKIN_ARM)
        L.circ(arm[-1], hand_r)
        return L

    def leg_layer(leg):
        leg = leg[:3]
        L = Layer()
        L.tube(leg, SKIN_LEG)
        if socks:
            k, ft = leg[1], leg[2]
            p = lerp(k, ft, 0.35)
            dv = perp(norm(sub(ft, k)))
            L.detail(line(f"M{P(add(p, mul(dv, SKIN_LEG/2)))} L{P(sub(p, mul(dv, SKIN_LEG/2)))}", THIN))
            p2 = lerp(k, ft, 0.47)
            L.detail(line(f"M{P(add(p2, mul(dv, SKIN_LEG/2)))} L{P(sub(p2, mul(dv, SKIN_LEG/2)))}", 2.2))
        return L

    def shoe(leg):
        k, ft = leg[1], leg[2]
        d = norm(sub(ft, k))
        # shoes point "forward": toward the side the knee is bent, default outward
        if len(leg) > 3 and isinstance(leg[3], tuple):
            fwd = norm(leg[3])
        else:
            side = leg[3] if len(leg) > 3 else (1 if ft[0] >= hip[0] else -1)
            fwd = mul(perp(d), -1) if side > 0 else perp(d)
            if abs(d[1]) < 0.5:  # lying / horizontal legs: toe points up
                fwd = (0, -1)
        c = add(ft, mul(fwd, 6))
        ang = math.degrees(math.atan2(fwd[1], fwd[0]))
        s = ellipse(add(c, mul(d, 3)), 17, 10.5, LW, "#fff", ang)
        if shoes == "cleats":
            for t in (-10, 0, 10):
                p = add(add(c, mul(d, 15)), mul(fwd, t))
                s = circle(p, 3, 2.4) + s
        if shoes in ("shoes", "cleats"):
            s += line(f"M{P(add(c, mul(fwd, -2)))} l{P(mul(d, -6))}", 2.4)
        return s

    order_back_arms = [i for i in range(len(j["arms"])) if i not in front_arms]

    # far limbs first
    for i in order_back_arms:
        out.append(arm_layer(j["arms"][i]).svg())
    for leg in j["legs"]:
        out.append(leg_layer(leg).svg())
        if shoes:
            out.append(shoe(leg))
        else:
            out.append(circle(leg[2], 11.5))

    # bottoms
    if outfit in ("tee", "jersey"):
        S = Layer()
        S.path(rounded_path([add(sub(hip, mul(u, 14)), mul(v, hw)), add(sub(hip, mul(u, 14)), mul(v, -hw)),
                             add(add(hip, mul(u, 14)), mul(v, -hw)), add(add(hip, mul(u, 14)), mul(v, hw))], 6))
        for leg in j["legs"]:
            a, k = leg[0], leg[1]
            S.tube([a, lerp(a, k, 0.5)], SKIN_LEG + 13)
        if outfit == "jersey":
            for leg in j["legs"]:
                a, k = leg[0], leg[1]
                p = lerp(a, k, 0.42)
                dv = perp(norm(sub(k, a)))
                S.detail(line(f"M{P(add(p, mul(dv, (SKIN_LEG+13)/2)))} L{P(sub(p, mul(dv, (SKIN_LEG+13)/2)))}", 2.4))
        out.append(S.svg())
    elif outfit == "tee_pants":
        S = Layer()
        S.path(rounded_path([add(sub(hip, mul(u, 14)), mul(v, hw)), add(sub(hip, mul(u, 14)), mul(v, -hw)),
                             add(add(hip, mul(u, 14)), mul(v, -hw)), add(add(hip, mul(u, 14)), mul(v, hw))], 6))
        for leg in j["legs"]:
            S.tube([leg[0], leg[1], lerp(leg[1], leg[2], 0.82)], SKIN_LEG + 8)
        out.append(S.svg())

    # shirt / dress
    T = Layer()
    top_l = add(add(neck, mul(u, 6)), mul(v, sw)); top_r = add(add(neck, mul(u, 6)), mul(v, -sw))
    if outfit == "dress":
        bot = add(hip, mul(u, 34))
        T.path(rounded_path([top_l, top_r, add(bot, mul(v, -hw - 22)), add(bot, mul(v, hw + 22))], 10))
        T.detail(line(f"M{P(add(add(hip, mul(u, -12)), mul(v, hw - 2)))} Q{P(add(hip, mul(u, -8)))} {P(add(add(hip, mul(u, -12)), mul(v, -hw + 2)))}", THIN))
    else:
        bot = add(hip, mul(u, 2))
        T.path(rounded_path([top_l, top_r, add(bot, mul(v, -hw - 2)), add(bot, mul(v, hw + 2))], 10))
    for arm in j["arms"]:
        s, e = arm[0], arm[1]
        T.tube([s, lerp(s, e, 0.42)], SKIN_ARM + 11)
    # neckline
    nc = add(neck, mul(u, 6))
    if outfit == "jersey":
        T.detail(line(f"M{P(add(nc, mul(v, 11)))} L{P(add(nc, mul(u, 12)))} L{P(add(nc, mul(v, -11)))}", THIN))
    else:
        T.detail(line(f"M{P(add(nc, mul(v, 12)))} Q{P(add(nc, mul(u, 12)))} {P(add(nc, mul(v, -12)))}", THIN))
    if outfit == "jersey" and jersey:
        mid = lerp(neck, hip, 0.55)
        ang = math.degrees(math.atan2(u[1], u[0])) - 90
        T.detail(f'<g transform="translate({f(mid[0])} {f(mid[1])}) rotate({f(ang)})">' + text((0, 0), jersey, 30, 700, w=3) + "</g>")
    out.append(T.svg())

    for i in front_arms:
        out.append(arm_layer(j["arms"][i]).svg())

    if prop:
        out.append(prop)

    hc = sub(neck, mul(u, head_r * 0.92))
    ang = head_angle if head_angle is not None else math.degrees(math.atan2(u[1], u[0])) - 90
    out.append(head(hc, head_r, hair, face, ang, extras, eyes, nose))
    return "".join(out)


def stand(x, y, arms="down", s=1.0, legs="stand"):
    """Joint presets for a standing child whose feet are at (x, y)."""
    def T(p): return (x + p[0] * s, y + p[1] * s)
    neck = T((0, -168)); hip = T((0, -88))
    sl, sr = T((-24, -158)), T((24, -158))
    arm_sets = {
        "down":  [[sl, T((-40, -120)), T((-50, -82))], [sr, T((40, -120)), T((50, -82))]],
        "up":    [[sl, T((-46, -196)), T((-52, -238))], [sr, T((46, -196)), T((52, -238))]],
        "wave":  [[sl, T((-38, -122)), T((-44, -88))], [sr, T((56, -176)), T((62, -222))]],
        "wave2": [[sl, T((-56, -176)), T((-62, -222))], [sr, T((38, -122)), T((44, -88))]],
        "out":   [[sl, T((-58, -150)), T((-90, -150))], [sr, T((58, -150)), T((90, -150))]],
        "cheer": [[sl, T((-58, -188)), T((-78, -226))], [sr, T((58, -188)), T((78, -226))]],
        "hips":  [[sl, T((-50, -130)), T((-26, -104))], [sr, T((50, -130)), T((26, -104))]],
    }
    leg_sets = {
        "stand": [[T((-13, -86)), T((-15, -44)), T((-17, -6))], [T((13, -86)), T((15, -44)), T((17, -6))]],
        "wide":  [[T((-13, -86)), T((-26, -44)), T((-36, -6))], [T((13, -86)), T((26, -44)), T((36, -6))]],
    }
    return dict(neck=neck, hip=hip, arms=arm_sets[arms], legs=leg_sets[legs])


def bust(c, hair="short", face="smile", extras=(), outfit="tee", r=44, collar=None):
    """Head and shoulders portrait centered on c (head center)."""
    x, y = c
    L = Layer()
    L.path(f"M{P((x-r*1.45, y+r*2.3))} Q{P((x-r*1.45, y+r*1.12))} {P((x, y+r*1.08))} Q{P((x+r*1.45, y+r*1.12))} {P((x+r*1.45, y+r*2.3))} Z")
    if collar == "shirt":
        L.detail(shape(f"M{P((x-r*0.42, y+r*1.1))} L{P((x, y+r*1.55))} L{P((x-r*0.1, y+r*1.12))} Z", THIN))
        L.detail(shape(f"M{P((x+r*0.42, y+r*1.1))} L{P((x, y+r*1.55))} L{P((x+r*0.1, y+r*1.12))} Z", THIN))
        L.detail(line(f"M{P((x, y+r*1.55))} L{P((x, y+r*2.3))}", THIN))
        for k in (1.8, 2.1):
            L.detail(dot((x + r * 0.12, y + r * k), 2.6))
    elif collar and collar.startswith("jersey"):
        L.detail(line(f"M{P((x-r*0.34, y+r*1.1))} L{P((x, y+r*1.5))} L{P((x+r*0.34, y+r*1.1))}", THIN))
        num = collar.split(":")[1] if ":" in collar else ""
        if num:
            L.detail(text((x + r * 0.62, y + r * 1.85), num, r * 0.62, 700, w=2.6))
    elif collar == "stripes":
        L.detail(line(f"M{P((x-r*0.38, y+r*1.1))} Q{P((x, y+r*1.45))} {P((x+r*0.38, y+r*1.1))}", THIN))
        for k in (-1.0, -0.55, 0.55, 1.0):
            top = 1.55 if abs(k) > 0.8 else 1.4
            L.detail(line(f"M{P((x+k*r, y+r*top))} L{P((x+k*r, y+r*2.3))}", THIN))
    elif collar == "dress":
        L.detail(line(f"M{P((x-r*0.5, y+r*1.12))} Q{P((x, y+r*1.7))} {P((x+r*0.5, y+r*1.12))}", THIN))
        for i in range(-2, 3):
            L.detail(circle((x + i * r * 0.25, y + r * (1.48 - 0.06 * abs(i) ** 2 * 0.7)), r * 0.08, 2.4))
    else:
        L.detail(line(f"M{P((x-r*0.38, y+r*1.1))} Q{P((x, y+r*1.45))} {P((x+r*0.38, y+r*1.1))}", THIN))
    return L.svg() + head((x, y), r, hair, face, 0, extras)


# ------------------------------------------------------------- scenery
def ground(w, y, h, wavy=True, tufts=()):
    d = f"M0,{f(y)} " + (" ".join(f"Q{f(w*(i+0.5)/6)},{f(y-10 if i % 2 else y+6)} {f(w*(i+1)/6)},{f(y)}" for i in range(6)) if wavy else f"L{f(w)},{f(y)}")
    d += f" L{f(w)},{f(h)} L0,{f(h)} Z"
    out = shape(d)
    for tx in tufts:
        out += line(f"M{f(tx-8)},{f(y+28)} q4,-10 8,0 q4,-10 8,0", THIN)
    return out


def sun(c, r=30, rays=10):
    out = circle(c, r)
    for i in range(rays):
        a = 360 * i / rays
        out += line(f"M{P(polar(c, r + 10, a))} L{P(polar(c, r + 22, a))}", THIN)
    out += arc(c, r * 0.55, 30, 150, THIN)
    out += dot(add(c, (-r * 0.3, -r * 0.15)), 2.6) + dot(add(c, (r * 0.3, -r * 0.15)), 2.6)
    return out


def cloud(c, s=1.0):
    x, y = c
    d = (f"M{f(x-40*s)},{f(y+14*s)} Q{f(x-58*s)},{f(y+14*s)} {f(x-52*s)},{f(y-2*s)} Q{f(x-46*s)},{f(y-18*s)} {f(x-28*s)},{f(y-12*s)} "
         f"Q{f(x-20*s)},{f(y-36*s)} {f(x+4*s)},{f(y-30*s)} Q{f(x+24*s)},{f(y-28*s)} {f(x+28*s)},{f(y-10*s)} "
         f"Q{f(x+52*s)},{f(y-12*s)} {f(x+50*s)},{f(y+6*s)} Q{f(x+50*s)},{f(y+16*s)} {f(x+36*s)},{f(y+14*s)} Z")
    return shape(d)


def flower(c, s=1.0, stem=40):
    x, y = c
    out = line(f"M{f(x)},{f(y)} L{f(x)},{f(y+stem*s)}", LW)
    out += shape(f"M{f(x)},{f(y+stem*s*0.65)} q{f(14*s)},{f(-14*s)} {f(22*s)},{f(-6*s)} q{f(-8*s)},{f(14*s)} {f(-22*s)},{f(6*s)} Z", THIN)
    for i in range(5):
        out += circle(polar(c, 11 * s, -90 + 72 * i), 9 * s, THIN + 0.4)
    out += circle(c, 7 * s, THIN + 0.4)
    return out


def butterfly(c, s=1.0, ang=0):
    x, y = 0, 0
    out = ""
    for sx in (-1, 1):
        out += shape(f"M0,-2 C{f(sx*8*s)},{f(-22*s)} {f(sx*30*s)},{f(-22*s)} {f(sx*24*s)},{f(-2*s)} C{f(sx*20*s)},{f(6*s)} {f(sx*6*s)},{f(4*s)} 0,0 Z", THIN)
        out += shape(f"M0,0 C{f(sx*6*s)},{f(6*s)} {f(sx*22*s)},{f(10*s)} {f(sx*16*s)},{f(22*s)} C{f(sx*10*s)},{f(28*s)} {f(sx*2*s)},{f(14*s)} 0,2 Z", THIN)
    out += ellipse((0, 4 * s), 3.5 * s, 13 * s, THIN)
    out += line(f"M0,{f(-8*s)} q{f(-4*s)},{f(-10*s)} {f(-10*s)},{f(-12*s)} M0,{f(-8*s)} q{f(4*s)},{f(-10*s)} {f(10*s)},{f(-12*s)}", 2.2)
    return g(out, f"translate({f(c[0])} {f(c[1])}) rotate({f(ang)})")


def bird(c, s=1.0):
    x, y = c
    return line(f"M{f(x-14*s)},{f(y)} q{f(7*s)},{f(-9*s)} {f(14*s)},0 q{f(7*s)},{f(-9*s)} {f(14*s)},0", THIN)


def star(c, r=10, w=THIN):
    pts = [polar(c, r if i % 2 == 0 else r * 0.45, -90 + 36 * i) for i in range(10)]
    return shape(rounded_path(pts, 2), w)


def sparkle(c, r=10):
    x, y = c
    return shape(f"M{f(x)},{f(y-r)} Q{f(x+r*0.15)},{f(y-r*0.15)} {f(x+r)},{f(y)} Q{f(x+r*0.15)},{f(y+r*0.15)} {f(x)},{f(y+r)} Q{f(x-r*0.15)},{f(y+r*0.15)} {f(x-r)},{f(y)} Q{f(x-r*0.15)},{f(y-r*0.15)} {f(x)},{f(y-r)} Z", THIN)


def heart(c, s=1.0, w=LW):
    x, y = c
    return shape(f"M{f(x)},{f(y+30*s)} C{f(x-46*s)},{f(y-2*s)} {f(x-34*s)},{f(y-40*s)} {f(x)},{f(y-18*s)} C{f(x+34*s)},{f(y-40*s)} {f(x+46*s)},{f(y-2*s)} {f(x)},{f(y+30*s)} Z", w)


def waves(x0, x1, y, amp=10, n=8, w=LW):
    step = (x1 - x0) / n
    d = f"M{f(x0)},{f(y)}"
    for i in range(n):
        d += f" q{f(step/4)},{f(-amp)} {f(step/2)},0 q{f(step/4)},{f(amp)} {f(step/2)},0"
    return line(d, w)


def fish(c, s=1.0, flip=False):
    x, y = 0, 0
    out = shape(f"M{f(-26*s)},0 Q{f(-4*s)},{f(-22*s)} {f(20*s)},0 Q{f(-4*s)},{f(22*s)} {f(-26*s)},0 Z", THIN + 0.4)
    out += shape(f"M{f(18*s)},0 L{f(34*s)},{f(-13*s)} L{f(32*s)},{f(13*s)} Z", THIN + 0.4)
    out += dot((-14 * s, -3 * s), 2.6 * s)
    out += arc((-2 * s, 0), 10 * s, -50, 50, 2.4)
    tr = f"translate({f(c[0])} {f(c[1])})" + (" scale(-1 1)" if flip else "")
    return g(out, tr)


def soccer_ball(c, r=24, w=None):
    """Classic stitched ball: one center pentagon with seams out to the edge."""
    w = w or (LW if r > 18 else THIN)
    out = circle(c, r, w)
    pent = [polar(c, r * 0.36, -90 + 72 * i) for i in range(5)]
    out += shape(rounded_path(pent, 1.5), w * 0.8, "#fff")
    for i in range(5):
        a = -90 + 72 * i
        out += line(f"M{P(polar(c, r*0.36, a))} L{P(polar(c, r*0.68, a))}", w * 0.7)
        p1 = polar(c, r * 0.68, a)
        out += line(f"M{P(p1)} L{P(polar(c, r * 0.96, a - 22))} M{P(p1)} L{P(polar(c, r * 0.96, a + 22))}", w * 0.7)
    return out


def tile_frame(w, h, r=18):
    return f'<rect x="2" y="2" width="{f(w-4)}" height="{f(h-4)}" rx="{r}" fill="#fff" stroke="{INK}" stroke-width="{LW}"/>'
