"""Picture-card icons. Each returns SVG content for a 200 x 170 box."""
from kit import *

W, H = 200, 170
CX, CY = 100, 88


def leaf(c, ang, s=1.0, w=THIN + 0.6):
    x, y = 0, 0
    d = f"M0,0 Q{f(14*s)},{f(-16*s)} {f(36*s)},{f(-4*s)} Q{f(16*s)},{f(12*s)} 0,0 Z"
    vein = line(f"M{f(3*s)},{f(-1*s)} L{f(28*s)},{f(-4*s)}", 2.2)
    return g(shape(d, w) + vein, f"translate({f(c[0])} {f(c[1])}) rotate({f(ang)})")


# ------------------------------------------------------------------ fruit
def mango():
    body = shape("M70,70 C66,40 104,24 132,40 C162,58 160,110 132,132 C108,150 70,140 64,112 C60,96 72,86 70,70 Z")
    stem = line("M100,36 Q98,24 104,16", LW)
    return body + stem + leaf((104, 22), -20, 1.2) + line("M84,58 Q90,50 100,48", THIN)


def avocado():
    out = shape("M100,22 C120,22 126,48 136,74 C150,108 138,150 100,150 C62,150 50,108 64,74 C74,48 80,22 100,22 Z")
    out += shape("M100,46 C112,46 116,64 122,82 C130,106 122,134 100,134 C78,134 70,106 78,82 C84,64 88,46 100,46 Z", THIN)
    out += circle((100, 104), 18)
    out += arc((96, 100), 8, 200, 280, 2.4)
    return out


def plantain():
    out = shape("M28,58 C40,50 48,58 60,72 C84,100 126,108 160,84 C168,78 176,82 172,90 C150,128 92,132 56,104 C42,92 34,78 28,58 Z")
    out += line("M48,74 C70,104 122,116 162,92", THIN)
    out += shape("M24,52 L34,48 L36,60 L28,62 Z", THIN)
    out += shape("M170,82 L180,80 L178,90 L172,90 Z", THIN)
    return out


def coconut():
    out = circle((86, 86), 50)
    out += dot((64, 72), 4) + dot((78, 64), 4) + dot((74, 82), 4)
    for a in (200, 240, 290, 330, 20, 140, 170):
        p = polar((86, 86), 38, a)
        out += line(f"M{P(p)} l6,-3", 2.2)
    out += shape("M112,118 L192,118 Q190,156 152,156 Q114,156 112,118 Z")
    out += ellipse((152, 118), 40, 10)
    out += ellipse((152, 118), 30, 6, THIN)
    return out

def orange():
    out = circle((100, 96), 52)
    out += circle((100, 46), 5, THIN)
    out += leaf((102, 42), -35, 1.1)
    for p in ((76, 84), (118, 112), (90, 124), (124, 76), (70, 110), (104, 70)):
        out += dot(p, 2.4)
    out += arc((100, 96), 38, 200, 250, THIN)
    return out


def pineapple():
    out = ""
    for a, l in ((-30, 46), (-12, 58), (0, 64), (12, 58), (30, 46)):
        tip = polar((100, 64), l, -90 + a)
        base_l = polar((100, 64), 10, 180 + a * 2)
        base_r = polar((100, 64), 10, 0 + a * 2)
        out += shape(f"M{P(base_l)} Q{P(lerp(base_l, tip, 0.5))} {P(tip)} Q{P(lerp(base_r, tip, 0.5))} {P(base_r)} Z", THIN + 0.6)
    out += ellipse((100, 112), 38, 48)
    clip = '<clipPath id="pa"><ellipse cx="100" cy="112" rx="36" ry="46"/></clipPath>'
    grid = ""
    for i in range(-5, 6):
        grid += line(f"M{f(60+i*14)},60 l90,100", 2.4)
        grid += line(f"M{f(140+i*14)},60 l-90,100", 2.4)
    return out + f'<defs>{clip}</defs><g clip-path="url(#pa)">{grid}</g>' + ellipse((100, 112), 38, 48, LW, "none")


# ------------------------------------------------------------------- food
def plate(cx=100, cy=118, rx=72, ry=24):
    return ellipse((cx, cy), rx, ry) + ellipse((cx, cy - 2), rx - 16, ry - 8, THIN)


def soup_joumou():
    out = ""
    for x in (78, 100, 122):
        out += line(f"M{x},44 q-8,-9 0,-18 q8,-9 0,-18", THIN)
    out += shape("M30,78 L170,78 Q166,142 100,146 Q34,142 30,78 Z")
    out += ellipse((100, 78), 70, 14)
    out += shape("M72,76 q10,-8 22,-2 q-4,8 -22,2 Z", THIN)       # pumpkin piece
    out += shape("M112,74 q8,-6 20,0 q-6,8 -20,0 Z", THIN)
    out += line("M60,80 q6,-4 12,0", 2.4) + line("M134,82 q6,-4 12,0", 2.4)
    out += shape("M140,62 L176,22 L182,26 L148,68 Z", THIN)       # spoon handle
    out += shape("M92,150 L108,150", THIN)
    return out


def rice_beans():
    out = plate()
    out += shape("M50,110 Q52,66 100,62 Q148,66 150,110 Q100,124 50,110 Z")
    for (x, y) in ((70, 96), (86, 84), (104, 78), (122, 90), (136, 102), (94, 104), (116, 108), (80, 106), (110, 92), (128, 80)):
        out += ellipse((x, y), 5, 3.5, 2.4, "#fff", 30)
    out += leaf((130, 66), -60, 0.7)
    return out


def fried_plantain():
    out = plate()
    for (x, y, a) in ((66, 104, -8), (100, 96, 4), (134, 104, 10), (82, 122, 0), (118, 122, -6)):
        out += ellipse((x, y), 24, 14, LW, "#fff", a)
        out += ellipse((x, y), 13, 6.5, 2.4, "#fff", a)
    return out


def griyo():
    out = plate()
    for (x, y, s) in ((66, 104, 1), (96, 96, 1.1), (128, 102, 1), (82, 122, 0.9), (116, 122, 1)):
        d = f"M{f(x-16*s)},{f(y-6*s)} Q{f(x-14*s)},{f(y-16*s)} {f(x)},{f(y-14*s)} Q{f(x+16*s)},{f(y-14*s)} {f(x+16*s)},{f(y-2*s)} Q{f(x+18*s)},{f(y+12*s)} {f(x+2*s)},{f(y+12*s)} Q{f(x-18*s)},{f(y+12*s)} {f(x-16*s)},{f(y-6*s)} Z"
        out += shape(d)
        out += line(f"M{f(x-6*s)},{f(y-4*s)} q6,-4 12,0", 2.2)
    out += shape("M150,82 q10,-10 18,-4 q-4,10 -18,4 Z", THIN)
    return out


def pikliz():
    out = shape("M62,40 L138,40 L138,56 L62,56 Z")
    out += shape("M58,62 Q58,56 66,56 L134,56 Q142,56 142,62 L146,140 Q146,152 132,152 L68,152 Q54,152 54,140 Z")
    for (x1, y1, x2, y2) in ((70, 80, 96, 92), (104, 78, 128, 74), (72, 108, 92, 100), (102, 104, 130, 116), (76, 132, 100, 124), (110, 134, 132, 128), (90, 90, 112, 96)):
        out += line(f"M{x1},{y1} L{x2},{y2}", 2.6)
    out += shape("M150,108 C164,96 182,108 178,126 C172,146 158,150 156,160 C150,146 144,124 150,108 Z", THIN + 0.6)
    out += line("M160,100 q-2,-10 8,-14", THIN)
    out += line("M74,48 L126,48", 2.2)
    return out


def akra():
    out = plate()
    for (x, y) in ((70, 102), (104, 94), (136, 104), (86, 122), (120, 124)):
        pts = [polar((x, y), 19 if i % 2 == 0 else 16.5, a) for i, a in enumerate(range(0, 360, 24))]
        out += shape(smooth_path(pts, True, 0.2))
        out += line(f"M{x-6},{y-4} l5,3 M{x+2},{y+5} l6,-2", 2.2)
    return out

def carrot():
    out = leaf((96, 40), -110, 1.2) + leaf((100, 42), -70, 1.3) + leaf((104, 40), -40, 1.1)
    out += shape("M80,46 Q100,36 120,46 Q116,90 102,150 Q98,154 96,150 Q84,90 80,46 Z")
    for y, s in ((70, 1), (96, -1), (120, 1)):
        x = 100 + s * 12
        out += line(f"M{x - s*10},{y} l{s*10},2", THIN)
    return out


def tomato():
    out = shape("M100,50 C150,40 172,80 158,116 C146,148 54,148 42,116 C28,80 50,40 100,50 Z")
    out += shape("M100,52 L86,40 L96,46 L100,32 L104,46 L116,40 Z", THIN + 0.4)
    out += line("M100,34 q2,-8 8,-10", THIN)
    out += arc((128, 82), 16, 300, 360, THIN)
    return out


def corn():
    out = shape("M100,30 C126,30 132,70 128,104 C124,132 112,148 100,150 C88,148 76,132 72,104 C68,70 74,30 100,30 Z")
    clip = '<clipPath id="cn"><path d="M100,30 C126,30 132,70 128,104 C124,132 112,148 100,150 C88,148 76,132 72,104 C68,70 74,30 100,30 Z"/></clipPath>'
    grid = ""
    for x in range(78, 128, 12):
        grid += line(f"M{x},30 Q{x + (100 - x) * 0.2},90 {x + (100 - x) * 0.6},150", 2.2)
    for y in range(44, 150, 12):
        grid += line(f"M66,{y} L134,{y}", 2.2)
    out += f'<defs>{clip}</defs><g clip-path="url(#cn)">{grid}</g>'
    out += shape("M100,152 C80,146 60,118 56,80 C72,96 84,118 96,132 Z", THIN + 0.6)
    out += shape("M100,152 C120,146 140,118 146,76 C130,94 118,118 104,132 Z", THIN + 0.6)
    out += line("M100,30 q-6,-12 2,-20 M100,30 q6,-10 14,-14", THIN)
    return out


def bean_pod():
    out = shape("M26,104 C40,70 80,58 120,56 C150,54 170,40 178,48 C184,56 172,72 150,84 C116,104 70,124 40,124 C28,124 22,114 26,104 Z")
    for x, y in ((54, 102), (84, 90), (114, 78), (144, 68)):
        out += ellipse((x, y), 13, 10, THIN, "#fff", -18)
    out += line("M178,48 q8,-10 2,-22", THIN)
    return out


def eggplant():
    out = shape("M92,52 C70,70 52,100 58,128 C64,154 112,158 132,134 C148,114 132,90 118,62 Z")
    out += shape("M84,56 C88,40 116,38 124,58 L116,62 L108,54 L100,64 L92,54 Z", THIN + 0.6)
    out += line("M104,40 q0,-14 10,-20", LW)
    out += arc((84, 120), 18, 110, 170, THIN)
    return out


def cabbage():
    out = circle((100, 96), 54)
    out += shape("M100,46 C70,60 66,110 100,146 C134,110 130,60 100,46 Z", THIN + 0.6)
    out += line("M100,62 L100,142", THIN)
    for s in (-1, 1):
        out += line(f"M100,84 q{s*14},-8 {s*22},-22 M100,108 q{s*16},-8 {s*26},-22", 2.4)
        out += line(f"M{100+s*44},70 Q{100+s*30},100 {100+s*42},128", THIN)
    return out


# ------------------------------------------------------------------- home
def house():
    out = shape("M46,80 L46,148 L154,148 L154,80 Z")
    out += shape("M30,84 L100,26 L170,84 Z")
    out += shape("M128,52 L128,30 L144,30 L144,64 Z", THIN + 0.6)
    out += shape("M86,148 L86,108 Q86,100 94,100 L106,100 Q114,100 114,108 L114,148 Z", THIN + 0.6)
    out += shape("M58,96 L76,96 L76,116 L58,116 Z", THIN + 0.6) + line("M67,96 L67,116 M58,106 L76,106", 2.2)
    out += shape("M124,96 L142,96 L142,116 L124,116 Z", THIN + 0.6) + line("M133,96 L133,116 M124,106 L142,106", 2.2)
    out += dot((108, 126), 2.8)
    out += circle((100, 66), 8, THIN)
    return out


def door():
    out = shape("M64,150 L64,34 Q64,24 74,24 L126,24 Q136,24 136,34 L136,150 Z")
    out += shape("M76,40 L124,40 L124,84 L76,84 Z", THIN + 0.4)
    out += shape("M76,96 L124,96 L124,140 L76,140 Z", THIN + 0.4)
    out += circle((126, 92), 5, THIN)
    out += line("M50,150 L150,150", LW)
    return out


def window():
    out = shape("M52,36 L148,36 L148,128 L52,128 Z")
    out += line("M100,36 L100,128 M52,82 L148,82", THIN + 0.6)
    out += shape("M30,32 L52,36 L52,128 L30,134 Z", THIN + 0.6)
    out += shape("M170,32 L148,36 L148,128 L170,134 Z", THIN + 0.6)
    out += shape("M44,130 L156,130 L160,142 L40,142 Z", THIN + 0.6)
    out += line("M64,48 l12,-6 M64,58 l20,-10", 2.2)
    return out


def bed():
    out = shape("M28,62 L44,62 L44,150 L28,150 Z", THIN + 0.6)
    out += shape("M30,96 L170,96 L170,128 L30,128 Z")
    out += shape("M44,84 Q44,72 58,72 L82,72 Q94,72 94,84 Q94,96 82,96 L58,96 Q44,96 44,84 Z", THIN + 0.6)
    out += shape("M96,90 Q130,78 170,90 L170,112 L96,112 Z", THIN + 0.6)
    out += line("M30,128 L30,150 M170,128 L170,150", LW)
    out += line("M110,100 q8,6 16,0 M136,100 q8,6 16,0", 2.2)
    return out


def table():
    out = shape("M28,62 Q28,54 36,54 L164,54 Q172,54 172,62 L172,72 L28,72 Z")
    out += shape("M42,72 L52,72 L50,148 L44,148 Z", THIN + 0.6)
    out += shape("M148,72 L158,72 L156,148 L150,148 Z", THIN + 0.6)
    out += shape("M84,54 Q84,30 100,30 Q116,30 116,54 Z", THIN + 0.6)   # bowl on table
    out += ellipse((100, 32), 8, 6, THIN)
    out += line("M60,90 L140,90", THIN)
    return out


def chair():
    out = shape("M64,26 Q64,20 72,20 L128,20 Q136,20 136,26 L136,92 L64,92 Z")
    out += line("M80,34 L80,84 M100,34 L100,84 M120,34 L120,84", THIN)
    out += shape("M52,92 L148,92 L148,108 L52,108 Z")
    out += line("M60,108 L58,152 M140,108 L142,152", LW)
    out += line("M60,132 L140,132", THIN)
    return out


# ------------------------------------------------------------------ colors
def drop():
    out = shape("M100,24 C118,58 146,82 146,110 C146,136 126,152 100,152 C74,152 54,136 54,110 C54,82 82,58 100,24 Z")
    out += arc((100, 112), 26, 110, 160, THIN)
    return out


def big_heart():
    return heart((100, 92), 2.0) + arc((76, 74), 12, 200, 260, THIN)


def big_sun():
    return sun((100, 88), 36, 12)


def big_leaf():
    out = shape("M34,140 C30,90 70,36 164,30 C168,110 120,150 34,140 Z")
    out += line("M34,140 L150,46", THIN + 0.4)
    for t in (0.25, 0.45, 0.65):
        p = lerp((34, 140), (150, 46), t)
        out += line(f"M{P(p)} l-6,-30 M{P(p)} l30,6", 2.6)
    out += line("M34,140 l-10,14", LW)
    return out


def cat_sitting(s=1.0, x=100, y=96):
    def T(px, py): return (x + px * s, y + py * s)
    out = line(f"M{P(T(36,46))} C{P(T(84,44))} {P(T(84,4))} {P(T(64,-6))}", LW + 5) + line(f"M{P(T(36,46))} C{P(T(84,44))} {P(T(84,4))} {P(T(64,-6))}", LW - 1).replace(INK, "#fff", 1)
    out += ellipse(T(0, 20), 40 * s, 36 * s)
    out += shape(f"M{P(T(-30,-28))} L{P(T(-34,-66))} L{P(T(-10,-46))} Z M{P(T(30,-28))} L{P(T(34,-66))} L{P(T(10,-46))} Z")
    out += circle(T(0, -28), 32 * s)
    out += shape(f"M{P(T(-24,-50))} L{P(T(-26,-60))} L{P(T(-16,-52))} Z", 2)
    out += ellipse(T(-12, -32), 3.6, 5.5, 0, INK) + ellipse(T(12, -32), 3.6, 5.5, 0, INK)
    out += shape(f"M{P(T(-4,-20))} L{P(T(4,-20))} L{P(T(0,-15))} Z", 2.4)
    out += line(f"M{P(T(0,-15))} q-4,6 -10,4 M{P(T(0,-15))} q4,6 10,4", 2.4)
    out += line(f"M{P(T(-14,-16))} l-22,-4 M{P(T(-14,-12))} l-22,4 M{P(T(14,-16))} l22,-4 M{P(T(14,-12))} l22,4", 2)
    out += line(f"M{P(T(-14,40))} l0,14 M{P(T(14,40))} l0,14", 2.6)
    return out


def cat_icon():
    return cat_sitting(1.0, 96, 100)


def big_cloud():
    return cloud((100, 96), 1.5) + line("M64,108 q10,6 20,0", THIN)


# ---------------------------------------------------------------- animals
def dog():
    B = Layer()
    B.ell((112, 96), 46, 26)
    for x in (82, 100, 126, 144):
        B.tube([(x, 100), (x, 146)], 16)
    B.tube([(152, 88), (166, 70), (164, 52)], 9)
    out = B.svg()
    for x in (82, 100, 126, 144):
        out += ellipse((x + 3, 148), 12, 7, THIN)
    out += line("M58,86 q20,8 34,0", THIN)
    H = Layer()
    H.circ((62, 66), 32)
    H.ell((40, 82), 20, 15)
    out += ellipse((38, 66), 13, 28, LW, "#fff", 18)
    out += ellipse((88, 66), 13, 28, LW, "#fff", -18)
    out += H.svg()
    out += ellipse((30, 76), 8, 6, 0, INK)
    out += ellipse((54, 58), 3.8, 5.2, 0, INK) + ellipse((74, 58), 3.8, 5.2, 0, INK)
    out += line("M30,84 Q34,94 44,92", 2.6)
    out += line("M48,96 q-2,8 6,10", 2.6)
    return out

def chicken():
    out = shape("M40,86 C40,56 70,48 88,64 C104,78 120,64 136,44 C150,48 160,70 156,90 C152,126 124,140 96,140 C64,140 40,120 40,86 Z")
    out += circle((62, 58), 24)
    out += shape("M48,36 q4,-12 12,-6 q6,-12 14,-2 q10,-6 10,8 Z", THIN + 0.6)
    out += shape("M38,58 L24,64 L38,68 Z", THIN + 0.6)
    out += shape("M42,70 q-4,14 6,14 q6,-4 0,-14 Z", THIN)
    out += dot((58, 56), 3.8)
    out += shape("M84,96 C96,82 124,84 132,102 C120,118 96,120 84,96 Z", THIN + 0.6)
    out += line("M98,102 l18,0 M100,110 l16,0", 2.2)
    out += line("M84,140 L80,156 M80,156 l-8,2 M80,156 l6,2 M108,140 L112,156 M112,156 l-6,2 M112,156 l8,2", THIN)
    return out


def donkey():
    B = Layer()
    B.ell((116, 92), 46, 28)
    for x in (86, 102, 132, 148):
        B.tube([(x, 100), (x, 146)], 15)
    B.tube([(86, 84), (62, 52)], 32)
    out = line("M160,84 q14,10 12,34", THIN + 0.6) + shape("M168,114 l8,14 l-12,-2 Z", 2.6)
    out += B.svg()
    for x in (86, 102, 132, 148):
        out += shape(f"M{x-9},142 L{x+9},142 L{x+9},152 L{x-9},152 Z", THIN)
    out += shape("M60,36 L56,6 Q62,0 68,6 L70,38 Z", THIN + 0.6)
    out += shape("M50,38 L38,10 Q42,4 50,8 L60,36 Z", THIN + 0.6)
    H = Layer()
    H.ell((50, 56), 26, 22, -20)
    H.ell((30, 72), 18, 15, -20)
    out += H.svg()
    out += dot((24, 70), 2.6) + dot((36, 74), 2.6)
    out += ellipse((52, 50), 3.8, 5.2, 0, INK)
    out += line("M74,40 q14,14 22,36", THIN)
    out += line("M26,82 q6,4 12,2", 2.4)
    return out

def goat():
    B = Layer()
    B.ell((116, 94), 44, 26)
    for x in (88, 104, 132, 146):
        B.tube([(x, 100), (x, 148)], 13)
    B.tube([(88, 84), (64, 54)], 28)
    out = shape("M156,80 l16,-14 l-2,20 Z", 2.6)
    out += shape("M56,42 Q60,10 88,8 Q72,22 66,44 Z", THIN + 0.6)
    out += shape("M48,42 Q42,14 60,4 Q54,22 58,42 Z", THIN + 0.6)
    out += B.svg()
    for x in (88, 104, 132, 146):
        out += shape(f"M{x-8},146 L{x+8},146 L{x+8},154 L{x-8},154 Z", THIN)
    H = Layer()
    H.ell((50, 60), 22, 19, -25)
    H.ell((34, 76), 14, 13, -25)
    out += H.svg()
    out += shape("M70,52 L88,46 L82,58 Z", 2.6)
    out += shape("M30,86 Q30,104 38,108 Q44,96 40,86 Z", THIN)
    out += ellipse((50, 56), 3.6, 5, 0, INK)
    out += dot((30, 76), 2.4)
    out += line("M96,84 q6,6 12,0 M120,90 q6,6 12,0 M108,100 q6,6 12,0", 2.2)
    return out

def big_fish():
    out = shape("M30,90 Q80,30 140,86 Q80,150 30,90 Z")
    out += shape("M136,86 L178,54 Q172,88 178,122 Z")
    out += shape("M80,58 Q96,40 116,62 Z", THIN + 0.4)
    out += shape("M84,120 Q96,136 112,116 Z", THIN + 0.4)
    out += circle((56, 82), 8, THIN)
    out += dot((58, 82), 3.8)
    out += arc((70, 92), 22, -40, 40, THIN)
    for (x, y) in ((92, 80), (108, 90), (92, 100), (120, 78), (122, 100)):
        out += arc((x, y), 8, -60, 60, 2.2)
    out += line("M38,96 q6,4 12,0", 2.4)
    return out


def cat_icon_small():
    return cat_sitting(0.8, 100, 100)


def bowl_soup_small():
    return soup_joumou()


# ------------------------------------------------------------- soccer gear
def ball_icon():
    return soccer_ball((100, 90), 54) + line("M40,150 L160,150", THIN) + line("M150,72 l14,-6 M152,92 l18,0 M150,112 l14,6", THIN)


def jersey_icon(num="10"):
    d = ("M70,30 L84,24 Q100,40 116,24 L130,30 L166,52 L152,82 L136,74 L136,150 Q100,156 64,150 "
         "L64,74 L48,82 L34,52 Z")
    out = shape(d)
    out += line("M84,24 Q100,48 116,24", THIN)
    out += line("M48,82 L58,62 M152,82 L142,62", THIN)
    out += text((100, 100), num, 44, 700, w=3.4)
    return out


def shorts_icon():
    d = "M52,40 L148,40 L160,138 L110,140 L100,88 L90,140 L40,138 Z"
    out = shape(d)
    out += line("M52,54 L148,54", THIN)
    out += line("M96,54 q4,10 -4,16 M104,54 q-4,10 4,16", 2.4)
    out += line("M44,122 L92,124 M108,124 L156,122", 2.4)
    return out


def socks_icon():
    out = ""
    for dx in (-30, 30):
        x = 100 + dx
        d = f"M{x-16},26 L{x+16},26 L{x+16},104 Q{x+16},112 {x+26},116 L{x+34},120 Q{x+44},128 {x+34},144 L{x-8},144 Q{x-18},144 {x-18},132 L{x-16},104 Z"
        out += shape(d)
        out += line(f"M{x-16},40 L{x+16},40 M{x-16},58 L{x+16},58 M{x-16},68 L{x+16},68", 2.6)
        out += line(f"M{x+16},116 q-14,-4 -20,26", 2.4)
    return out


def cleat_icon():
    d = ("M30,104 Q28,78 52,74 L84,70 Q92,48 112,50 Q124,52 128,66 L158,84 Q176,94 172,112 "
         "L170,118 L34,120 Q30,118 30,104 Z")
    out = shape(d)
    out += shape("M30,118 L172,116 L170,126 Q168,130 160,130 L40,132 Q32,132 30,124 Z", THIN + 0.6)
    for x in (48, 74, 122, 148):
        out += shape(f"M{x-6},131 L{x+6},131 L{x+4},144 L{x-4},144 Z", 2.6)
    for i, x in enumerate((92, 102, 112)):
        out += line(f"M{x},{66 + i*4} l14,-6", 2.6)
    out += line("M52,96 Q90,92 128,98", 2.4)
    return out


def whistle_icon():
    out = shape("M60,70 L130,70 Q160,70 160,100 Q160,132 128,132 Q102,132 96,110 L64,108 Q54,108 54,98 L54,78 Q54,70 60,70 Z")
    out += circle((128, 100), 14, THIN)
    out += shape("M70,70 L70,60 L84,60 L84,70 Z", THIN)
    out += line("M152,74 q16,-20 4,-44 Q148,16 132,24", THIN)
    out += circle((134, 26), 6, THIN)
    out += line("M40,82 l-14,-6 M40,94 l-18,0 M40,106 l-14,6", THIN)
    return out


def goal_icon():
    out = shape("M30,140 L30,40 L170,40 L170,140 L158,140 L158,52 L42,52 L42,140 Z")
    clip = '<clipPath id="gl"><rect x="42" y="52" width="116" height="88"/></clipPath>'
    net = "".join(line(f"M{x},52 L{x},140", 1.8) for x in range(54, 158, 14))
    net += "".join(line(f"M42,{y} L158,{y}", 1.8) for y in range(64, 140, 14))
    out += f'<defs>{clip}</defs><g clip-path="url(#gl)">{net}</g>'
    out += line("M16,148 L184,148", LW)
    out += soccer_ball((126, 118), 16)
    return out


# --------------------------------------------------------------- bathroom
def bathtub():
    out = line("M150,40 L150,30 Q150,20 160,20 L168,20", THIN + 0.6)       # faucet
    out += shape("M164,20 L172,20 L172,32 L164,32 Z", 2.6)
    for x, y, r in ((52, 60, 12), (72, 50, 15), (96, 56, 13), (118, 48, 14), (138, 60, 11), (62, 76, 9), (128, 74, 9)):
        out += circle((x, y), r, THIN)
    out += shape("M20,80 L180,80 L180,92 Q180,132 140,136 L60,136 Q20,132 20,92 Z")
    out += line("M20,92 L180,92", THIN)
    out += line("M48,136 L42,152 M152,136 L158,152", LW)
    duck = shape("M110,74 Q110,62 122,62 Q134,62 132,74 L146,72 Q146,86 128,86 L114,86 Q106,84 110,74 Z", 2.6)
    duck += shape("M100,66 L110,64 L110,70 Z", 2.2) + dot((116, 67), 2.2)
    return out + duck


def sink():
    out = shape("M92,22 L108,22 L108,34 L126,34 Q132,34 132,40 L132,44 L120,44 L120,40 L108,40 L108,50 L92,50 Z", THIN + 0.6)
    out += circle((80, 42), 7, THIN) + circle((146, 42), 7, THIN)
    out += shape("M28,58 L172,58 L172,72 L28,72 Z")
    out += shape("M38,72 L162,72 Q160,110 100,112 Q40,110 38,72 Z")
    out += ellipse((100, 82), 10, 4, 2.4)
    out += shape("M84,112 L116,112 L112,150 L88,150 Z", THIN + 0.6)
    out += shape("M128,58 L150,58 Q154,52 148,48 L130,48 Q124,52 128,58 Z", 2.4)     # soap
    out += shape("M124,46 q-4,-8 4,-10 q6,2 2,10 Z", 2.2)
    return out


def toilet():
    out = shape("M70,20 L150,20 Q156,20 156,26 L156,74 L64,74 L64,26 Q64,20 70,20 Z")
    out += shape("M120,30 L140,30 L140,36 L120,36 Z", 2.4)
    out += shape("M40,82 Q40,74 48,74 L152,74 Q160,74 160,82 L160,90 L40,90 Z")
    out += shape("M44,90 L156,90 Q154,122 120,128 L116,150 L84,150 L80,128 Q46,122 44,90 Z")
    out += line("M56,100 Q100,112 144,100", THIN)
    out += line("M70,150 L130,150", LW)
    # roll of paper beside
    out += ellipse((178, 112), 12, 14) + ellipse((178, 112), 4, 5, 2.4)
    return out
