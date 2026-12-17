"""Ann Jwe Foutbòl! / Let's Play Soccer!: a Kreyòl–English move-and-color book.

No team, league, tournament, brand or player names, logos or crests appear
anywhere: jerseys only carry plain numbers and the ball is a plain stitched
ball.
"""
import random
from kit import *
from book import *
import icons as I
from respire import grass, GY
from bonjou import word_grid, back_cover

BOOK = "Ann Jwe Foutbòl!<br>Let's Play Soccer!"


# --------------------------------------------------------------- scenery
def goal_front(x, y, w, h, net=True):
    """A goal seen from the front, bottom-left corner at (x, y)."""
    out = ""
    if net:
        for i in range(1, int(w // 22)):
            out += line(f"M{f(x + i * w / (w // 22))},{f(y - h)} L{f(x + i * w / (w // 22))},{f(y)}", 1.8)
        for i in range(1, int(h // 22)):
            out += line(f"M{f(x)},{f(y - i * h / (h // 22))} L{f(x + w)},{f(y - i * h / (h // 22))}", 1.8)
    L = Layer()
    L.tube([(x, y), (x, y - h), (x + w, y - h), (x + w, y)], 11)
    return out + L.svg()


def pitch(lines=True):
    out = ground(600, GY, 520, wavy=False)
    if lines:
        out += line(f"M0,{GY+42} L600,{GY+42}", THIN)
    return out


def motion(c, n=3, length=34, ang=180, gap=14):
    out = ""
    for i in range(n):
        p = add(c, mul(perp(norm(polar((0, 0), 1, ang))), (i - (n - 1) / 2) * gap))
        q = polar(p, length - abs(i - (n - 1) / 2) * 10, ang)
        out += line(f"M{P(p)} L{P(q)}", THIN)
    return out


def dashed_arrow(pts):
    d = smooth_path(pts)
    a, b = pts[-2], pts[-1]
    dirv = norm(sub(b, a))
    tip1 = add(b, add(mul(dirv, -16), mul(perp(dirv), 9)))
    tip2 = add(b, add(mul(dirv, -16), mul(perp(dirv), -9)))
    return (f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="2 10" stroke-linecap="round"/>'
            + line(f"M{P(tip1)} L{P(b)} L{P(tip2)}", 3))


def bottle(c, ang=0, s=1.0):
    x, y = 0, 0
    out = shape(f"M{f(-11*s)},{f(-20*s)} L{f(11*s)},{f(-20*s)} Q{f(14*s)},{f(-20*s)} {f(14*s)},{f(-14*s)} L{f(14*s)},{f(30*s)} Q{f(14*s)},{f(36*s)} {f(8*s)},{f(36*s)} L{f(-8*s)},{f(36*s)} Q{f(-14*s)},{f(36*s)} {f(-14*s)},{f(30*s)} L{f(-14*s)},{f(-14*s)} Q{f(-14*s)},{f(-20*s)} {f(-11*s)},{f(-20*s)} Z", THIN + 0.6)
    out += shape(f"M{f(-7*s)},{f(-20*s)} L{f(-7*s)},{f(-30*s)} L{f(7*s)},{f(-30*s)} L{f(7*s)},{f(-20*s)} Z", THIN)
    out += line(f"M{f(-14*s)},{f(0)} L{f(14*s)},{f(0)} M{f(-14*s)},{f(16*s)} L{f(14*s)},{f(16*s)}", 2.2)
    return g(out, f"translate({f(c[0])} {f(c[1])}) rotate({f(ang)})")


def burst(c, r=26):
    out = ""
    for i in range(8):
        a = 360 * i / 8 + 22
        out += line(f"M{P(polar(c, r, a))} L{P(polar(c, r + 16, a))}", THIN)
    return out


# ------------------------------------------------------------------ poses
def kick_pose(dx=0, dy=0, s=1.0):
    """Follow-through of a kick facing right: the kicking leg swings forward and down,
    meeting the ball low. Returns the joints and the ball center at the moment of contact."""
    def T(x, y): return (dx + x * s, dy + y * s)
    j = dict(neck=T(262, 264), hip=T(262, 342),
             arms=[[T(254, 272), T(222, 290), T(200, 274)], [T(270, 274), T(300, 260), T(322, 246)]],
             legs=[[T(256, 344), T(250, 392), T(254, 436), (1, 0)],
                   [T(268, 344), T(306, 380), T(338, 412), (1, 0.15)]])
    return j, T(374, 410)


def s_cover():
    out = pitch() + grass([60, 560])
    out += goal_front(330, GY - 2, 240, 140)
    out += sun((520, 70), 30) + cloud((110, 70), 0.9) + cloud((300, 46), 0.6)
    j, b = kick_pose(-90, 6, 1.0)
    out += kid(j, hair="braids", outfit="jersey", jersey="9", shoes="cleats", socks=True, face="grin")
    out += soccer_ball(b, 22) + line(f"M{P(add(b, (26, -18)))} l14,-8 M{P(add(b, (30, 0)))} l16,0 M{P(add(b, (26, 18)))} l14,8", THIN)
    out += kid(stand(470, GY + 6, "cheer", 1.0, "wide"), hair="short", outfit="jersey", jersey="4", shoes="cleats", socks=True, eyes="happy", face="grin")
    return out


def s_warmup():
    out = pitch() + grass([80, 520]) + sun((530, 64), 28) + cloud((90, 66), 0.8)
    out += kid(stand(170, GY + 6, "out", 1.05, "wide"), hair="puffs", outfit="jersey", jersey="3", shoes="cleats", socks=True, face="grin")
    for hx in (170 - 90 * 1.05, 170 + 90 * 1.05):
        hy = GY + 6 - 150 * 1.05
        out += arc((hx, hy), 30, 200, 340, THIN) + arc((hx, hy), 30, 20, 120, THIN)
        out += line(f"M{P(polar((hx, hy), 30, 120))} l-10,-2 M{P(polar((hx, hy), 30, 120))} l2,-10", THIN)
    j = stand(420, GY + 6, "down", 1.05)
    def T(x, y): return (420 + x * 1.05, GY + 6 + y * 1.05)
    j["legs"] = [[T(-13, -86), T(-15, -44), T(-17, -6)], [T(13, -86), T(34, -118), T(30, -70), -1]]
    j["arms"] = [[T(-24, -158), T(-52, -138), T(-40, -110)], [T(24, -158), T(52, -176), T(44, -206)]]
    out += kid(j, hair="cap", outfit="jersey", jersey="7", shoes="cleats", socks=True, face="grin")
    out += line(f"M{P(T(60, -100))} l0,-24 M{P(T(72,-94))} l0,-16", THIN)
    return out


def s_dribble():
    out = pitch() + grass([60, 300, 560]) + cloud((120, 70), 0.9) + cloud((460, 50), 0.7)
    out += goal_front(470, GY - 2, 120, 90)
    j = dict(neck=(292, 258), hip=(280, 336),
             arms=[[(284, 268), (254, 292), (232, 280)], [(300, 270), (326, 294), (346, 276)]],
             legs=[[(274, 338), (246, 372), (212, 384), (1, 0.3)], [(286, 338), (324, 368), (322, 432), (1, 0)]])
    out += kid(j, hair="curly", outfit="jersey", jersey="11", shoes="cleats", socks=True, face="grin")
    out += soccer_ball((376, 418), 20) + motion((180, 330), 3, 40, 180, 18)
    return out


def s_kick():
    out = pitch() + grass([60, 560]) + sun((90, 70), 28)
    out += goal_front(420, GY - 2, 160, 110)
    j, b = kick_pose(-30, -42, 1.12)
    out += kid(j, hair="pony", outfit="jersey", jersey="8", shoes="cleats", socks=True, face="grin")
    out += soccer_ball(add(b, (60, -40)), 24) + motion(add(b, (28, -22)), 3, 40, 200)
    return out


def s_pass():
    out = pitch() + grass([300, 560]) + cloud((300, 60), 0.9)
    jp, bp = kick_pose(-120, 30, 0.95)
    out += kid(jp, hair="short", outfit="jersey", jersey="5", shoes="cleats", socks=True, face="grin")
    j = stand(470, GY + 6, "down", 1.0, "wide")
    j["arms"][1] = [j["arms"][1][0], (520, 290), (548, 268)]
    out += kid(j, hair="braids", outfit="jersey", jersey="6", shoes="cleats", socks=True, face="grin")
    out += soccer_ball(bp, 20)
    out += dashed_arrow([add(bp, (28, -6)), (340, 384), (410, 404)])
    return out


def s_balance():
    out = pitch() + grass([70, 540]) + sun((520, 70), 28)
    out += cloud((100, 80), 0.8)
    j = dict(neck=(300, 262), hip=(300, 340),
             arms=[[(286, 272), (246, 266), (206, 254)], [(314, 272), (354, 266), (394, 254)]],
             legs=[[(292, 342), (292, 390), (290, 436), (-1, 0)], [(308, 342), (350, 366), (356, 386), (1, 0.2)]])
    out += kid(j, hair="bun", outfit="jersey", jersey="2", shoes="cleats", socks=True, face="smile")
    out += soccer_ball((366, 414), 26)
    out += bird((200, 160)) + bird((240, 186), 0.8)
    return out


def s_keeper():
    out = pitch() + grass([40, 560])
    out += goal_front(80, GY - 2, 440, 250)
    def T(x, y): return (300 + x * 1.15, GY + 4 + y * 1.15)
    j = dict(neck=T(0, -168), hip=T(0, -88),
             arms=[[T(-24, -158), T(-52, -206), T(-30, -262)], [T(24, -158), T(52, -206), T(30, -262)]],
             legs=[[T(-13, -86), T(-28, -44), T(-38, -6)], [T(13, -86), T(28, -44), T(38, -6)]])
    out += kid(j, hair="braids", outfit="jersey", jersey="1", shoes="cleats", socks=True, face="grin", hand_r=15)
    out += soccer_ball(T(0, -268), 24)
    return out


def s_goal():
    out = pitch() + grass([60, 560])
    out += goal_front(330, GY - 2, 250, 150)
    out += soccer_ball((490, 360), 22)
    for c in ((120, 90), (230, 60), (420, 120), (540, 80), (70, 220)):
        out += star(c, 14)
    for c in ((180, 150), (500, 200), (360, 60)):
        out += sparkle(c, 12)
    out += kid(stand(220, GY - 14, "cheer", 1.15, "wide"), hair="braids", outfit="jersey", jersey="10", shoes="cleats", socks=True, eyes="happy", face="grin")
    out += line("M190,446 q30,8 60,0", THIN)
    return out


def s_water():
    out = pitch() + grass([70, 530]) + sun((520, 72), 32)
    out += ellipse((300, 432), 140, 20)
    j = dict(neck=(300, 282), hip=(300, 372),
             arms=[[(276, 292), (240, 334), (250, 384)], [(324, 292), (364, 330), (342, 300)]],
             legs=[[(286, 376), (214, 398), (312, 414)], [(314, 376), (386, 398), (288, 414)]])
    out += kid(j, hair="short", outfit="jersey", jersey="7", shoes="cleats", socks=False, eyes="closed", face="smile", front_arms=(1,), head_r=40)
    out += bottle((356, 290), 12, 1.1)
    out += shape("M242,196 q-8,14 0,18 q8,-4 0,-18 Z", 2.6) + shape("M362,186 q-8,14 0,18 q8,-4 0,-18 Z", 2.6)
    out += soccer_ball((470, 414), 22)
    return out


def s_highfive():
    out = pitch() + grass([80, 520]) + cloud((90, 70), 0.8) + cloud((510, 60), 0.8)
    a = stand(210, GY + 6, "down", 1.1)
    a["arms"][1] = [a["arms"][1][0], (268, 236), (288, 192)]
    b = stand(390, GY + 6, "down", 1.1)
    b["arms"][0] = [b["arms"][0][0], (332, 236), (312, 192)]
    out += kid(a, hair="puffs", outfit="jersey", jersey="12", shoes="cleats", socks=True, face="grin")
    out += kid(b, hair="cap", outfit="jersey", jersey="3", shoes="cleats", socks=True, face="grin")
    out += burst((300, 186), 26)
    return out


# ------------------------------------------------------------- other pages
def field_page():
    out = ""
    x0, y0, x1, y1 = 70, 120, 530, 430
    cy = (y0 + y1) / 2
    out += f'<rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}" fill="#fff" stroke="{INK}" stroke-width="{LW}"/>'
    out += line(f"M300,{y0} L300,{y1}", LW) + circle((300, cy), 52) + dot((300, cy), 5)
    for sx in (1, -1):
        xa = x0 if sx > 0 else x1
        out += line(f"M{xa},{cy-90} L{xa+sx*80},{cy-90} L{xa+sx*80},{cy+90} L{xa},{cy+90}", LW)
        out += line(f"M{xa},{cy-44} L{xa+sx*32},{cy-44} L{xa+sx*32},{cy+44} L{xa},{cy+44}", THIN)
        gx = xa - sx * 30
        out += f'<rect x="{min(gx, xa)}" y="{cy-36}" width="30" height="72" fill="#fff" stroke="{INK}" stroke-width="{LW}"/>'
        for k in range(1, 4):
            out += line(f"M{min(gx, xa) + k*7.5},{cy-36} L{min(gx, xa) + k*7.5},{cy+36}", 1.8)
        for k in range(1, 6):
            out += line(f"M{min(gx, xa)},{cy-36+k*12} L{min(gx, xa)+30},{cy-36+k*12}", 1.8)
    for (fx, fy) in ((x0, y0), (x1, y0), (x0, y1), (x1, y1)):
        out += line(f"M{fx},{fy} L{fx},{fy-34}", THIN) + shape(f"M{fx},{fy-34} L{fx+22},{fy-27} L{fx},{fy-20} Z", 2.6)
    for (sx, sy) in ((150, 170), (190, 380), (420, 200), (450, 370), (250, 230), (360, 330)):
        out += line(f"M{sx-8},{sy} q4,-10 8,0 q4,-10 8,0", 2.4)
    out += soccer_ball((330, cy - 6), 12)
    labels = [
        ("Teren", "teh-REN · field", (130, 488), (170, 400), "middle"),
        ("Gòl", "GAWL · goal", (520, 488), (545, cy + 30), "middle"),
        ("Liy mitan", "LEE mee-TAHN · halfway line", (300, 488), (300, 412), "middle"),
        ("Wonn mitan", "WOHN mee-TAHN · center circle", (300, 52), (300, cy - 52), "middle"),
        ("Drapo kwen", "drah-POH KWEN · corner flag", (100, 52), (x0 + 10, y0 - 28), "middle"),
        ("Filè", "fee-LEH · net", (500, 52), (x1 + 22, cy - 20), "middle"),
    ]
    for item in labels:
        w, p, pos, tgt, anc = item
        a = (pos[0], pos[1] + (-28 if pos[1] > 300 else 22))
        out += leader(a, tgt)
        out += label(pos, w, p, anc, 24)
    return out


def people_tiles():
    bx = (100, 66)
    jw = bust(bx, "short", "grin", collar="jersey:9", r=38)
    gloves = ""
    for s in (-1, 1):
        c = (100 + s * 68, 58)
        L = Layer(); L.ell(c, 17, 21); L.tube([add(c, (0, 14)), add(c, (0, 34))], 18)
        L.detail(line(f"M{f(c[0]-9)},{f(c[1]+24)} L{f(c[0]+9)},{f(c[1]+24)}", 2.4))
        gloves += L.svg()
    gd = bust(bx, "puffs", "grin", collar="jersey:1", r=38) + gloves
    ab = bust(bx, "short", "smile", collar="stripes", r=38)
    ab += line("M82,108 L100,138 L118,108", 2.4) + shape("M92,138 L112,138 Q118,138 118,146 Q118,154 108,154 L96,154 Q90,154 90,146 Z", THIN)
    at = bust(bx, "cap", "smile", collar="shirt", r=38)
    tm = bust((56, 78), "braids", "grin", collar="jersey", r=27) + bust((144, 78), "short", "grin", collar="jersey", r=27) + bust((100, 64), "puffs", "grin", collar="jersey", r=29)
    fn = (line("M38,150 L54,40", THIN + 0.8) + shape("M54,40 L100,52 L50,70 Z", THIN) + bust((112, 66), "curly", "grin", r=38)
          + star((90, 78), 7, 2.4) + star((134, 78), 7, 2.4))
    return [(jw, "Jwè", "ZHWEH · player"), (gd, "Gadyen", "gah-DYEN · goalkeeper"), (ab, "Abit", "ah-BEET · referee"),
            (at, "Antrenè", "ahn-treh-NEH · coach"), (tm, "Ekip", "eh-KEEP · team"), (fn, "Fanatik", "fah-nah-TEEK · fan")]


def count_page():
    counts = [3, 1, 4, 2, 5]
    art = ""
    for i, n in enumerate(counts):
        y = 62 + i * 112
        for k in range(n):
            art += soccer_ball((60 + k * 74, y), 28)
        art += f'<rect x="452" y="{y-38}" width="100" height="76" rx="14" fill="#fff" stroke="{INK}" stroke-width="{LW}"/>'
        if i < 4:
            art += line(f"M24,{y+56} L576,{y+56}", 2, 'stroke-dasharray="2 9"')
    return f'<div class="frame">{svg(art, 600, 580)}</div>'


def maze(seed=7, cols=9, rows=9):
    rnd = random.Random(seed)
    cell = 54
    ox, oy = (600 - cols * cell) / 2, 54
    walls = {(c, r): {"N", "S", "E", "W"} for c in range(cols) for r in range(rows)}
    seen = {(0, 0)}
    stack = [(0, 0)]
    dirs = {"N": (0, -1, "S"), "S": (0, 1, "N"), "E": (1, 0, "W"), "W": (-1, 0, "E")}
    while stack:
        c, r = stack[-1]
        opts = [(d, c + dx, r + dy, o) for d, (dx, dy, o) in dirs.items() if (c + dx, r + dy) in walls and (c + dx, r + dy) not in seen]
        if not opts:
            stack.pop(); continue
        d, nc, nr, o = rnd.choice(opts)
        walls[(c, r)].discard(d); walls[(nc, nr)].discard(o)
        seen.add((nc, nr)); stack.append((nc, nr))
    walls[(0, 0)].discard("N")
    walls[(cols - 1, rows - 1)].discard("S")
    d = ""
    for (c, r), ws in walls.items():
        x, y = ox + c * cell, oy + r * cell
        if "N" in ws: d += f"M{f(x)},{f(y)} L{f(x+cell)},{f(y)} "
        if "W" in ws: d += f"M{f(x)},{f(y)} L{f(x)},{f(y+cell)} "
        if r == rows - 1 and "S" in ws: d += f"M{f(x)},{f(y+cell)} L{f(x+cell)},{f(y+cell)} "
        if c == cols - 1 and "E" in ws: d += f"M{f(x+cell)},{f(y)} L{f(x+cell)},{f(y+cell)} "
    out = line(d, LW)
    out += soccer_ball((ox + cell / 2, oy - 26), 20)
    gx = ox + (cols - 0.5) * cell
    out += g(I.goal_icon(), f"translate({f(gx - 40)} {f(oy + rows*cell + 2)}) scale(0.4)")
    return f'<div class="frame">{svg(out, 600, 620)}</div>'


def jersey_page():
    art = g(shape("M70,30 L84,24 Q100,40 116,24 L130,30 L166,52 L152,82 L136,74 L136,150 Q100,156 64,150 L64,74 L48,82 L34,52 Z", 2.0)
            + line("M84,24 Q100,48 116,24", 1.4) + line("M48,82 L58,62 M152,82 L142,62", 1.4),
            "translate(20 0) scale(2.8)")
    art += f'<rect x="196" y="262" width="168" height="34" rx="10" fill="none" stroke="{INK}" stroke-width="2.4" stroke-dasharray="3 7"/>'
    art += f'<text x="280" y="250" font-family="Nunito" font-weight="700" font-size="15" text-anchor="middle" fill="{INK}">Non / Name</text>'
    art += f'<rect x="215" y="312" width="130" height="110" rx="14" fill="none" stroke="{INK}" stroke-width="2.4" stroke-dasharray="3 7"/>'
    art += f'<text x="280" y="446" font-family="Nunito" font-weight="700" font-size="15" text-anchor="middle" fill="{INK}">Nimewo / Number</text>'
    return f'<div class="frame">{svg(art, 600, 470)}</div>'


def build():
    pages = []
    cover = (f'<div style="text-align:center;margin-top:4px">'
             f'<div style="font-family:Fredoka;font-weight:700;font-size:76px;line-height:1">Ann Jwe Foutbòl!</div>'
             f'<div style="font-family:Fredoka;font-weight:500;font-size:32px;margin-top:6px">Let\'s Play Soccer!</div>'
             f'<div style="display:inline-block;border:3px solid #1a1a1a;border-radius:99px;padding:6px 20px;margin:16px 0 18px;font-weight:800;font-size:15px">'
             f'Yon liv Kreyòl pou koloriye ak bouje · A Kreyòl move-and-color book</div></div>'
             + scene(s_cover(), extra_top=30)
             + '<div style="text-align:center;margin-top:22px"><div style="font-family:Fredoka;font-weight:600;font-size:28px">Kouri · Choute · Jwe ansanm</div>'
               '<div style="font-size:18px;font-weight:600;margin-top:4px">Run · Kick · Play together</div>'
               '<div style="font-family:Fredoka;font-weight:600;font-size:17px;margin-top:22px">by Niara Comrie · Auric Movement</div></div>')
    pages.append(page(cover))
    pages.append(page(head("Ekipman", "Soccer gear", BOOK) + tiles([
        (I.ball_icon(), "Boul", "BOOL · ball"), (I.jersey_icon("7"), "Mayo", "mah-YOH · jersey"), (I.shorts_icon(), "Chòt", "SHAWT · shorts"),
        (I.socks_icon(), "Chosèt", "shoh-SET · socks"), (I.cleat_icon(), "Krampon", "krahm-POHN · cleats"), (I.whistle_icon(), "Siflèt", "see-FLET · whistle")], BOOK)
        + say("Ki sa ou bezwen pou jwe? Koloriye l!", "What do you need to play? Color it in!") + foot()))
    pages.append(page(head("Teren an", "The field", BOOK) + f'<div class="frame">{svg(field_page(), 600, 540)}</div>'
                      + say("Koloriye teren an vèt! Desinen yon jwè sou teren an.", "Color the field green! Draw a player on the field.") + foot()))
    pages.append(page(head("Moun yo", "The people", BOOK) + tiles(people_tiles(), BOOK)
                      + say("Kiyès ou ta renmen ye nan jwèt la?", "Who would you like to be in the game?") + foot()))
    moves = [
        ("Chofe kò ou", "Warm up", s_warmup,
         "Fè wonn ak bra ou. Leve jenou ou wo, youn apre lòt!", "Make circles with your arms. Lift your knees up high, one after the other!"),
        ("Kouri ak boul la", "Run with the ball", s_dribble,
         "Kouri dousman ak boul la. Pouse l ak ti kou pye!", "Run gently with the ball. Push it along with little taps of your foot!"),
        ("Choute!", "Kick!", s_kick,
         "Gade boul la. Balanse janm ou epi choute!", "Look at the ball. Swing your leg and kick!"),
        ("Pase!", "Pass!", s_pass,
         "Pase boul la bay zanmi ou. Nou jwe ansanm!", "Pass the ball to your friend. We play together!"),
        ("Kenbe ekilib", "Balance", s_balance,
         "Mete yon pye sou boul la. Lonje bra ou. Konte jiska senk!", "Put one foot on the ball. Stretch out your arms. Count to five!"),
        ("Gadyen an", "The goalkeeper", s_keeper,
         "Gadyen an kenbe boul la ak de men l. Ou ka kenbe l tou?", "The goalkeeper catches the ball with both hands. Can you catch it too?"),
        ("Gòl!", "Goal!", s_goal,
         "Gòl! Leve bra ou, sote epi danse!", "Goal! Raise your arms, jump and dance!"),
        ("Bwè dlo", "Water break", s_water,
         "Bwè dlo epi pran souf ou. Respire dousman.", "Drink some water and catch your breath. Breathe slowly."),
        ("Byen jwe!", "Good game!", s_highfive,
         "Bay zanmi ou senk! Di: Byen jwe!", "High-five your friends! Say: Good game!"),
    ]
    for t, sub, fn, ky, en in moves:
        pages.append(page(head(t, sub, BOOK) + scene(fn()) + say(ky, en) + foot()))
    pages.append(page(head("Konte boul yo", "Count the balls", BOOK) + count_page()
                      + say("Konte boul yo. Ekri chif la nan bwat la.", "Count the balls. Write the number in the box.") + foot()))
    pages.append(page(head("Labirent", "Maze", BOOK) + maze()
                      + say("Ede boul la rive nan gòl la!", "Help the ball get to the goal!") + foot()))
    pages.append(page(head("Mayo pa m", "My jersey", BOOK) + jersey_page()
                      + say("Desinen mayo pa w! Ekri non ou ak nimewo ou.", "Design your own jersey! Write your name and your number.")
                      + '<div class="note">Chwazi koulè ekip ou. Ou ka mete zetwal, flè oswa bann sou li!<br>Pick your team colors. You can add stars, flowers or stripes!</div>' + foot()))
    cols = [
        ("Ekipman · Gear", [("Boul", "BOOL", "ball"), ("Mayo", "mah-YOH", "jersey"), ("Chòt", "SHAWT", "shorts"), ("Chosèt", "shoh-SET", "socks"), ("Krampon", "krahm-POHN", "cleats"), ("Siflèt", "see-FLET", "whistle")]),
        ("Moun yo · People", [("Jwè", "ZHWEH", "player"), ("Gadyen", "gah-DYEN", "goalkeeper"), ("Abit", "ah-BEET", "referee"), ("Antrenè", "ahn-treh-NEH", "coach"), ("Ekip", "eh-KEEP", "team"), ("Fanatik", "fah-nah-TEEK", "fan")]),
        ("Teren an · The field", [("Teren", "teh-REN", "field"), ("Gòl", "GAWL", "goal"), ("Filè", "fee-LEH", "net"), ("Liy mitan", "LEE mee-TAHN", "halfway line"), ("Drapo kwen", "drah-POH KWEN", "corner flag")]),
        ("Aksyon · Actions", [("Kouri", "koo-REE", "run"), ("Choute", "shoo-TAY", "kick"), ("Pase", "pah-SAY", "pass"), ("Kenbe", "ken-BAY", "catch / hold"), ("Sote", "soh-TAY", "jump")]),
        ("Pawòl · Things to say", [("Ann jwe!", "ahn ZHWAY", "let's play!"), ("Gòl!", "GAWL", "goal!"), ("Byen jwe!", "BYEN ZHWAY", "good game!"), ("Pase m li!", "pah-SAY m lee", "pass it to me!")]),
        ("Kò ou · Your body", [("Pye", "PYAY", "foot"), ("Janm", "ZHAHM", "leg"), ("Jenou", "zheh-NOO", "knee"), ("Men", "MEN", "hand"), ("Tèt", "TET", "head")]),
    ]
    pages.append(page(head("Mo pou aprann", "Words to learn", BOOK) + word_grid(cols)
                      + '<div class="note" style="margin-top:22px;border:3px solid #1a1a1a;border-radius:20px;padding:16px 20px">'
                        '<b style="font-size:20px">Pou granmoun / For grown-ups</b><br>Say each move out loud in Kreyòl while your child does it: '
                        '<i>Kouri! Choute! Sote!</i> Keep play gentle and fun, take water breaks, and cheer every try.</div>' + foot()))
    pages.append(back_cover(
        "Ann Jwe!",
        "Lace up and play! Little ones learn soccer words in Haitian Creole while they run, kick, pass and balance, then color every page.",
        "Yon liv pou timoun aprann mo foutbòl an Kreyòl pandan y ap bouje, jwe ak koloriye.",
        ["Soccer gear, the field and the people in the game", "Nine move-along pages: warm up, run, kick, pass, balance, catch", "Count the balls, a maze and design-your-own jersey", "A word list with pronunciation"],
        "Also try <b>Bonjou! My First Kreyòl Words</b> and <b>Respire ak Mwen / Breathe With Me</b>.",
        I.ball_icon()))
    return doc("Ann Jwe Foutbòl! Let's Play Soccer!", pages)


if __name__ == "__main__":
    import sys
    open(sys.argv[1], "w").write(build())
