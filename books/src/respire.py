"""Respire ak Mwen / Breathe With Me: a move-and-color book."""
from kit import *
from book import *
import math

BOOK = "Respire ak Mwen<br>Breathe With Me"
GY = 440  # ground line in scenes


def grass(xs, y=GY + 30):
    return "".join(line(f"M{x-9},{y} q4,-12 9,0 q5,-12 9,0", THIN) for x in xs)


def mango_tree(x, y, s=1.0):
    def T(px, py): return (x + px * s, y + py * s)
    trunk = shape(f"M{P(T(-18,0))} Q{P(T(-12,-80))} {P(T(-16,-150))} L{P(T(16,-150))} Q{P(T(12,-80))} {P(T(20,0))} Z")
    trunk += line(f"M{P(T(-4,-30))} q6,-10 2,-22 M{P(T(6,-90))} q-4,-10 0,-18", THIN)
    cc = T(0, -232)
    d = ""
    n = 11
    for i in range(n):
        a0 = 360 * i / n; a1 = 360 * (i + 1) / n
        p0 = (cc[0] + 112 * s * math.cos(math.radians(a0)), cc[1] + 88 * s * math.sin(math.radians(a0)))
        p1 = (cc[0] + 112 * s * math.cos(math.radians(a1)), cc[1] + 88 * s * math.sin(math.radians(a1)))
        m = ((a0 + a1) / 2)
        pm = (cc[0] + 140 * s * math.cos(math.radians(m)), cc[1] + 112 * s * math.sin(math.radians(m)))
        d += ("M" + P(p0) if i == 0 else "") + " Q" + P(pm) + " " + P(p1)
    crown = shape(d + " Z")
    crown += line(f"M{P(T(-50,-200))} q14,-12 28,-4 M{P(T(30,-250))} q14,-12 28,-4 M{P(T(-30,-270))} q12,-10 24,-2", THIN)
    fruits = ""
    for px, py in ((-66, -176), (52, -182), (-6, -214), (80, -232), (-74, -248)):
        c = T(px, py)
        fruits += line(f"M{P(c)} l0,-12", THIN)
        fruits += shape(f"M{P(add(c,(-11,2)))} C{P(add(c,(-14,26)))} {P(add(c,(14,30)))} {P(add(c,(12,6)))} C{P(add(c,(10,-6)))} {P(add(c,(-8,-6)))} {P(add(c,(-11,2)))} Z", THIN + 0.6)
    return trunk + crown + fruits


def palm(x, y, s=1.0, lean=1):
    def T(px, py): return (x + px * s, y + py * s)
    trunk = shape(f"M{P(T(-14,0))} Q{P(T(-10*lean-4,-120))} {P(T(-30*lean,-230))} L{P(T(-30*lean+18,-230))} Q{P(T(10-10*lean,-120))} {P(T(14,0))} Z")
    for i in range(1, 8):
        a = lerp(T(-14, 0), T(-30 * lean, -230), i / 8); b = lerp(T(14, 0), T(-30 * lean + 18, -230), i / 8)
        trunk += line(f"M{P(a)} Q{P(add(lerp(a, b, 0.5), (0, 6)))} {P(b)}", 2.4)
    top = T(-30 * lean + 9, -232)
    fronds = ""
    for ang, ln in ((-170, 110), (-140, 100), (-100, 80), (-50, 100), (-15, 110), (160, 90), (20, 90)):
        tip = polar(top, ln * s, ang)
        mid = add(polar(top, ln * s * 0.5, ang), (0, -18 * s))
        side = perp(norm(sub(tip, top)))
        d = f"M{P(top)} Q{P(add(mid, mul(side, 16*s)))} {P(tip)} Q{P(add(mid, mul(side, -6*s)))} {P(top)} Z"
        fronds += shape(d, THIN + 0.6)
    nuts = "".join(circle(add(top, (dx * s, dy * s)), 12 * s, THIN + 0.6) for dx, dy in ((-12, 12), (10, 14), (0, 26)))
    return trunk + nuts + fronds


def sailboat(c, s=1.0):
    x, y = c
    out = shape(f"M{f(x-40*s)},{f(y)} L{f(x+40*s)},{f(y)} L{f(x+28*s)},{f(y+18*s)} L{f(x-28*s)},{f(y+18*s)} Z", THIN + 0.6)
    out += line(f"M{f(x)},{f(y)} L{f(x)},{f(y-70*s)}", THIN)
    out += shape(f"M{f(x+4*s)},{f(y-64*s)} L{f(x+36*s)},{f(y-8*s)} L{f(x+4*s)},{f(y-8*s)} Z", THIN + 0.6)
    out += shape(f"M{f(x-4*s)},{f(y-54*s)} L{f(x-28*s)},{f(y-8*s)} L{f(x-4*s)},{f(y-8*s)} Z", THIN + 0.6)
    return out


def mat(c, w, h):
    x, y = c
    return (f'<rect x="{f(x-w/2)}" y="{f(y-h/2)}" width="{f(w)}" height="{f(h)}" rx="{f(h/2.4)}" fill="#fff" stroke="{INK}" stroke-width="{LW}"/>'
            + f'<rect x="{f(x-w/2+12)}" y="{f(y-h/2+12)}" width="{f(w-24)}" height="{f(h-24)}" rx="{f(h/3)}" fill="none" stroke="{INK}" stroke-width="2" stroke-dasharray="2 8" stroke-linecap="round"/>')


def breath(c, flip=False):
    x, y = c
    s = -1 if flip else 1
    return line(f"M{f(x)},{f(y)} q{f(s*10)},-8 {f(s*20)},0 t{f(s*20)},0", 2.6) + line(f"M{f(x+s*6)},{f(y+12)} q{f(s*8)},-6 {f(s*16)},0 t{f(s*16)},0", 2.6)


# ------------------------------------------------------------------ scenes
def s_cover():
    out = ground(600, GY, 520) + grass([120, 470, 540])
    out += sun((520, 80), 34) + cloud((110, 80), 1.0) + cloud((330, 60), 0.7)
    out += flower((60, 400), 1.1) + flower((550, 398), 1.1) + flower((505, 410), 0.8, 30)
    out += butterfly((90, 230), 1.1, -12) + butterfly((520, 240), 1.0, 14)
    out += kid(stand(225, GY + 6, "cheer", 1.12), hair="puffs", outfit="dress", eyes="happy", face="grin", shoes=None)
    out += kid(stand(375, GY + 6, "cheer", 1.12), hair="short", eyes="happy", face="grin", shoes=None)
    return out


def s_mango():
    out = ground(600, GY, 520) + grass([60, 260, 560])
    out += sun((520, 80), 32)
    out += mango_tree(170, GY + 8, 1.15)
    out += kid(stand(410, GY + 6, "up", 1.25), hair="braids", outfit="tee", shoes=None, face="grin")
    out += bird((300, 70)) + bird((340, 100), 0.8)
    return out


def s_breathe():
    out = ground(600, GY, 520) + grass([70, 540])
    sx, sy = 470, GY
    rise = ""
    for a in range(200, 341, 28):
        rise += line(f"M{P(polar((sx, sy), 66, a))} L{P(polar((sx, sy), 84, a))}", THIN)
    out += rise + f'<path d="M{sx-52},{sy} A52,52 0 0 1 {sx+52},{sy} Z" fill="#fff" stroke="{INK}" stroke-width="{LW}"/>'
    out += cloud((110, 90), 0.9) + cloud((250, 60), 0.6)
    out += ellipse((300, 430), 130, 22)
    j = dict(neck=(300, 282), hip=(300, 372),
             arms=[[(276, 292), (244, 336), (286, 348)], [(324, 292), (356, 336), (314, 348)]],
             legs=[[(286, 376), (214, 398), (312, 414)], [(314, 376), (386, 398), (288, 414)]])
    out += kid(j, hair="braids", eyes="closed", face="calm", front_arms=(0, 1), shoes=None, head_r=40)
    out += breath((352, 222)) + breath((248, 222), True)
    return out


def s_fish():
    out = f'<rect x="0" y="0" width="600" height="520" fill="#fff"/>'
    out += waves(-10, 610, 40, 10, 10) + waves(-10, 610, 78, 8, 12, THIN)
    out += ground(600, 448, 520)
    for x, h in ((40, 70), (70, 50), (560, 80)):
        out += line(f"M{x},450 q-14,-{h/3} 0,-{h*2/3} q14,-{h/6} 0,-{h}", LW)
    out += fish((470, 150), 1.1, True) + fish((100, 170), 0.9) + fish((520, 380), 0.8, True)
    out += circle((180, 250), 8, THIN) + circle((196, 222), 6, THIN) + circle((186, 200), 4, THIN)
    out += star((140, 470), 14) + shape("M430,470 q10,-18 20,0 q-10,8 -20,0 Z", THIN)
    j = dict(neck=(262, 330), hip=(362, 336),
             arms=[[(266, 322), (214, 300), (168, 292)], [(266, 340), (212, 330), (164, 324)]],
             legs=[[(362, 330), (420, 322), (480, 318)], [(362, 344), (420, 350), (480, 352)]])
    out += kid(j, hair="back", face="none", eyes="none", shoes=None, head_angle=-90)
    return out


def s_cat():
    import icons
    out = ground(600, GY, 520) + grass([60, 560]) + sun((520, 74), 30) + cloud((110, 80), 0.9)
    out += mat((300, 440), 320, 36)
    j = dict(neck=(236, 318), hip=(356, 318),
             arms=[[(244, 312), (236, 366), (232, 420)], [(250, 326), (244, 374), (242, 424)]],
             legs=[[(350, 320), (352, 414), (426, 420)], [(362, 328), (368, 418), (444, 424)]])
    out += kid(j, hair="puffs", face="smile", shoes=None, head_angle=0)
    out += (f'<path d="M232,270 Q300,226 372,272" fill="none" stroke="{INK}" stroke-width="2.6" '
            f'stroke-dasharray="3 9" stroke-linecap="round"/>' + line("M362,262 L374,273 L358,278", 2.6))
    out += g(icons.cat_sitting(0.9, 0, 0), "translate(500 372)")
    return out


def s_butterfly():
    out = ground(600, GY, 520) + grass([70, 300, 540])
    out += flower((70, 380), 1.2) + flower((530, 376), 1.2) + flower((110, 405), 0.8, 30)
    out += butterfly((110, 120), 1.3, -14) + butterfly((470, 100), 1.0, 10) + butterfly((520, 200), 0.8, -8)
    out += cloud((300, 60), 0.8)
    j = dict(neck=(300, 288), hip=(300, 376),
             arms=[[(276, 298), (252, 344), (292, 404)], [(324, 298), (348, 344), (308, 404)]],
             legs=[[(286, 380), (200, 372), (288, 414)], [(314, 380), (400, 372), (312, 414)]])
    out += kid(j, hair="curly", face="grin", front_arms=(0, 1), shoes=None, head_r=40)
    out += line("M182,350 q-12,8 -6,24 M170,342 q-18,12 -10,36", THIN)
    out += line("M418,350 q12,8 6,24 M430,342 q18,12 10,36", THIN)
    return out


def s_sea():
    out = sun((90, 80), 28)
    out += bird((180, 70)) + bird((220, 96), 0.8) + bird((420, 60), 0.9)
    out += sailboat((480, 250), 1.1)
    out += waves(-10, 610, 270, 12, 8) + waves(-10, 610, 320, 10, 9, THIN) + waves(-10, 610, 368, 10, 8, THIN)
    out += ground(600, GY, 520) + grass([100, 520])
    out += shape("M120,470 q10,-18 20,0 q-10,8 -20,0 Z", THIN) + star((480, 478), 12)
    j = dict(neck=(278, 262), hip=(300, 350),
             arms=[[(296, 266), (316, 206), (266, 160)], [(258, 278), (246, 322), (258, 362)]],
             legs=[[(290, 352), (282, 396), (280, 436)], [(310, 352), (320, 396), (324, 436)]])
    out += kid(j, hair="bun", face="smile", outfit="dress", shoes=None, head_r=40)
    return out


def s_rest():
    out = f'<rect x="0" y="0" width="600" height="520" fill="#fff"/>'
    out += f'<path d="M512,70 A42,42 0 1 0 540,140 A34,34 0 1 1 512,70 Z" fill="#fff" stroke="{INK}" stroke-width="{LW}" stroke-linejoin="round"/>'
    for c, r in (((90, 80), 12), ((220, 50), 9), ((340, 100), 11), ((420, 40), 8), ((60, 200), 9), ((560, 230), 10), ((400, 170), 7)):
        out += sparkle(c, r)
    out += mat((300, 360), 400, 120)
    j = dict(neck=(222, 360), hip=(326, 360),
             arms=[[(228, 342), (270, 330), (312, 326)], [(228, 378), (270, 390), (312, 394)]],
             legs=[[(326, 350), (392, 346), (454, 344)], [(326, 370), (392, 374), (454, 376)]])
    out += g(kid(j, hair="short", eyes="closed", face="calm", shoes=None, head_r=40), "translate(300 360) scale(1.12) translate(-300 -360)")
    out += text((176, 270), "z", 30, 600, fill="#fff", w=3) + text((150, 236), "z", 40, 600, fill="#fff", w=3) + text((118, 192), "Z", 54, 600, fill="#fff", w=3.4)
    return out


def build():
    pages = []
    cover = (f'<div style="text-align:center;margin-top:4px">'
             f'<div style="font-family:Fredoka;font-weight:700;font-size:74px;line-height:1">Respire ak Mwen</div>'
             f'<div style="font-family:Fredoka;font-weight:500;font-size:30px;margin-top:6px">Breathe With Me</div>'
             f'<div style="display:inline-block;border:3px solid #1a1a1a;border-radius:99px;padding:6px 20px;margin:16px 0 18px;font-weight:800;font-size:15px">'
             f'Yon liv pou koloriye ak bouje · A move-and-color book</div></div>'
             + scene(s_cover())
             + '<div style="text-align:center;margin-top:22px"><div style="font-family:Fredoka;font-weight:600;font-size:28px">Lonje · Respire · Souri</div>'
               '<div style="font-size:18px;font-weight:600;margin-top:4px">Stretch · Breathe · Smile</div>'
               '<div style="font-family:Fredoka;font-weight:600;font-size:17px;margin-top:22px">by Niara Comrie · Auric Movement</div></div>')
    pages.append(page(cover))
    spreads = [
        ("Pye Mango", "Mango Tree", s_mango,
         "Kanpe dwat. Leve bra ou wo, tankou branch pye mango a. Respire!",
         "Stand tall. Reach your arms up high, like the branches of the mango tree. Breathe!"),
        ("Respire", "Breathe", s_breathe,
         "Chita dousman. Mete men ou sou vant ou. Respire byen fon.",
         "Sit quietly. Put your hands on your belly. Take a deep breath in, and out."),
        ("Ti pwason", "Little fish", s_fish,
         "Kouche sou vant ou. Lonje bra ou devan. Naje tankou yon ti pwason!",
         "Lie on your belly. Stretch your arms out in front. Swim like a little fish!"),
        ("Ti chat", "Little cat", s_cat,
         "Mete men ou ak jenou ou atè. Fè do ou won tankou yon chat. Miyaw!",
         "Put your hands and knees on the floor. Round your back like a cat. Meow!"),
        ("Papiyon", "Butterfly", s_butterfly,
         "Chita. Mete pla pye ou ansanm. Bat zèl ou dousman!",
         "Sit down. Put the bottoms of your feet together. Flap your wings gently!"),
        ("Lanmè", "The sea", s_sea,
         "Kanpe. Leve yon bra wo epi panche sou kote, tankou yon vag lanmè.",
         "Stand up. Raise one arm high and lean to the side, like a wave in the sea."),
        ("Dousman", "Slowly", s_rest,
         "Kouche sou do ou. Fèmen je ou. Respire dousman, dousman.",
         "Lie on your back. Close your eyes. Breathe slowly, slowly."),
    ]
    for t, sub, fn, ky, en in spreads:
        pages.append(page(head(t, sub, BOOK) + scene(fn(), extra_top=20) + say(ky, en) + foot()))
    from bonjou import back_cover  # imported here: bonjou.py imports from this file
    pages.append(back_cover(
        "Respire ak Mwen",
        "Stretch, breathe and smile! Little ones grow tall like a mango tree, swim like a little fish and stretch like a cat, "
        "learning Haitian Creole words as they move. Then they color every page.",
        "Yon liv pou timoun bouje, respire epi koloriye, an Kreyòl ak an Anglè.",
        ["Seven gentle poses, each with a picture to color", "Mango tree, breathe, little fish, little cat, butterfly, the sea and slowly",
         "Simple Kreyòl and English directions to read aloud", "A calm way to start or end the day"],
        "Also try <b>Bonjou! My First Kreyòl Words</b> and <b>Ann Jwe Foutbòl! / Let's Play Soccer!</b>",
        butterfly((100, 88), 2.6)))
    return doc("Respire ak Mwen coloring book", pages)


if __name__ == "__main__":
    import sys
    open(sys.argv[1], "w").write(build())
