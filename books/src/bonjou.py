"""Bonjou! My First Kreyòl Words: a Kreyòl–English coloring book."""
from kit import *
from book import *
import icons as I
from respire import palm, grass, GY

BOOK = "Bonjou! My First Kreyòl Words"


def bubble(x, y, w, h, tail_x, txt_lines, size=24):
    d = (f"M{f(x+16)},{f(y)} L{f(x+w-16)},{f(y)} Q{f(x+w)},{f(y)} {f(x+w)},{f(y+16)} L{f(x+w)},{f(y+h-16)} Q{f(x+w)},{f(y+h)} {f(x+w-16)},{f(y+h)} "
         f"L{f(tail_x+12)},{f(y+h)} L{f(tail_x)},{f(y+h+22)} L{f(tail_x-6)},{f(y+h)} L{f(x+16)},{f(y+h)} Q{f(x)},{f(y+h)} {f(x)},{f(y+h-16)} "
         f"L{f(x)},{f(y+16)} Q{f(x)},{f(y)} {f(x+16)},{f(y)} Z")
    out = shape(d)
    n = len(txt_lines)
    for i, t in enumerate(txt_lines):
        cy = y + h / 2 + (i - (n - 1) / 2) * size * 1.1
        out += (f'<text x="{f(x+w/2)}" y="{f(cy)}" font-family="Fredoka" font-weight="600" font-size="{size}" '
                f'text-anchor="middle" dominant-baseline="central" fill="{INK}">{t}</text>')
    return out


def hello_scene(bubbles=False):
    out = ground(600, GY, 520) + grass([90, 300, 520])
    if not bubbles:
        out += sun((528, 74), 30) + cloud((90, 70), 0.9)
    out += palm(548, GY + 6, 0.8, 1) if not bubbles else ""
    out += flower((50, 398), 1.1) + flower((96, 414), 0.8, 30)
    out += kid(stand(220, GY + 6, "wave2", 1.18), hair="puffs", outfit="dress", face="grin", extras=())
    out += kid(stand(370, GY + 6, "wave", 1.18), hair="short", face="grin")
    for c, flip in (((148, 150), -1), ((448, 150), 1)):
        out += line(f"M{f(c[0])},{f(c[1])} q{f(flip*10)},-12 0,-26", THIN) + line(f"M{f(c[0]+flip*12)},{f(c[1]+6)} q{f(flip*12)},-18 0,-38", THIN)
    if bubbles:
        out += bubble(40, 50, 190, 80, 170, ["Bonjou!", "Kijan ou ye?"], 24)
        out += bubble(370, 50, 190, 80, 410, ["Mwen byen,", "mèsi!"], 24)
    return out


def cover():
    art = hello_scene()
    art += g(I.pineapple(), "translate(452 318) scale(0.62)")
    art += g(I.mango(), "translate(60 330) scale(0.5)")
    inner = (f'<div style="display:flex;justify-content:space-between;align-items:flex-end;margin-bottom:16px">'
             f'<div><div style="font-family:Fredoka;font-weight:700;font-size:86px;line-height:0.9">Bonjou!</div>'
             f'<div style="font-family:Fredoka;font-weight:500;font-size:30px;margin-top:6px">My First Kreyòl Words</div></div>'
             f'<div style="font-family:Fredoka;font-weight:600;font-size:16px;text-align:right;line-height:1.3;margin-bottom:8px">A Kreyòl–English<br>coloring book</div></div>'
             + scene(art, extra_top=40)
             + '<div style="text-align:center;margin-top:22px"><div style="font-family:Fredoka;font-weight:600;font-size:28px">Premye mo mwen an Kreyòl</div>'
               '<div style="font-size:18px;font-weight:600;margin-top:4px">Words, colors and pictures to color</div></div>'
               '<div class="foot"><div style="font-family:Fredoka;font-weight:600;font-size:17px">by Niara Comrie</div><div class="brand" style="font-size:14px">Auric Movement</div></div>')
    return page(inner)


def greetings():
    phrases = [
        ("Bonjou", "bohn-ZHOO · Good morning / Hello"), ("Bonswa", "bohn-SWAH · Good afternoon / Good evening"),
        ("Kijan ou ye?", "kee-ZHAHN oo YAY · How are you?"), ("Mwen byen, mèsi", "mwen BYEN, meh-SEE · I'm fine, thank you"),
        ("Kijan ou rele?", "kee-ZHAHN oo ray-LAY · What's your name?"), ("Mwen rele…", "mwen ray-LAY · My name is…"),
        ("Souple / Mèsi", "soo-PLAY / meh-SEE · Please / Thank you"), ("Orevwa", "oh-ray-VWAH · Goodbye"),
    ]
    rows = "".join(f'<div><div style="font-family:Fredoka;font-weight:600;font-size:22px">{k}</div>'
                   f'<div style="font-size:14px;font-weight:600;margin-top:2px">{e}</div></div>' for k, e in phrases)
    body = (head("Bonjou!", "Hello!", BOOK) + scene(hello_scene(True), h=470, extra_top=-30)
            + f'<div style="display:grid;grid-template-columns:1fr 1fr;gap:12px 28px;margin-top:18px">{rows}</div>' + foot())
    return page(body)


def tile_page(title, sub, items, after=""):
    return page(head(title, sub, BOOK) + tiles(items, BOOK) + after + foot(), "compact" if len(items) > 6 else "")


def numbers():
    words = [("En", "EN"), ("De", "DAY"), ("Twa", "TWAH"), ("Kat", "KAHT"), ("Senk", "SENK"),
             ("Sis", "SEES"), ("Sèt", "SET"), ("Uit", "WEET"), ("Nèf", "NEF"), ("Dis", "DEES")]
    cells = ""
    for i, (w, p) in enumerate(words):
        n = i + 1
        art = text((60, 52), str(n), 76, 700, fill="#fff", w=4.6)
        rows = [min(5, n), max(0, n - 5)]
        for r, cnt in enumerate(rows):
            for k in range(cnt):
                x = 60 + (k - (cnt - 1) / 2) * 21
                art += circle((x, 118 + r * 22), 8.5, THIN)
        cells += (f'<div class="tile" style="padding:6px 4px 10px">{svg(art, 120, 150)}'
                  f'<div class="w" style="font-size:25px">{w}</div><div class="p">{p}</div></div>')
    grid = f'<div class="grid" style="grid-template-columns:repeat(5,1fr);gap:12px">{cells}</div>'
    return page(head("Chif", "Numbers 1–10", BOOK) + grid
                + say("Konte epi koloriye wonn yo!", "Count and color the circles!")
                + '<div class="note" style="margin-top:22px;border:3px dashed #1a1a1a;border-radius:20px;padding:16px 20px;height:2.1in">'
                  '<b>Desinen 3 bagay ou renmen.</b><br>Draw 3 things you love.</div>' + foot())


def body_page():
    s = 2.0
    k = kid(stand(0, 0, "down", 1.0), hair="braids", face="smile", nose=True, extras=("bow",))
    art = g(k, f"translate(300 572) scale({s})")
    def T(x, y): return (300 + x * s, 572 + y * s)
    labels = [
        ("Tèt", "TET · head", (150, 90), T(-24, -228), "end"),
        ("Je", "ZHAY · eyes", (150, 190), T(-14, -199), "end"),
        ("Nen", "NEN · nose", (450, 150), T(2, -190), "start"),
        ("Bouch", "BOOSH · mouth", (450, 236), T(6, -180), "start"),
        ("Bra", "BRAH · arm", (150, 330), T(-42, -116), "end"),
        ("Men", "MEN · hand", (450, 400), T(50, -82), "start"),
        ("Janm", "ZHAHM · leg", (150, 470), T(-15, -44), "end"),
        ("Pye", "PYAY · foot", (450, 540), T(22, -6), "start"),
    ]
    for w, p, pos, tgt, anc in labels:
        lx = pos[0] + (8 if anc == "end" else -8)
        art += leader((lx, pos[1] - 8), tgt)
        art += label((pos[0] - (6 if anc == "end" else -6), pos[1]), w, p, anc, 30)
    return page(head("Kò mwen", "My body", BOOK) + f'<div class="frame">{svg(art, 600, 600)}</div>'
                + say("Manyen tèt ou! Manyen pye ou!", "Touch your head! Touch your feet!") + foot())


def match_page():
    words = ["Chat", "Mango", "Kay", "Kawòt", "Soup joumou"]
    pics = [I.house, I.carrot, I.cat_icon, I.soup_joumou, I.mango]
    art = ""
    for i, w in enumerate(words):
        y = 70 + i * 112
        art += (f'<text x="40" y="{y}" font-family="Fredoka" font-weight="600" font-size="38" dominant-baseline="central" fill="{INK}">{w}</text>')
        art += circle((300, y), 8, THIN, INK) + circle((400, y), 8, THIN, INK)
        art += g(pics[i](), f"translate(432 {y - 52}) scale(0.6)")
    return page(head("Konekte!", "Match it!", BOOK) + f'<div class="frame">{svg(art, 600, 600)}</div>'
                + say("Trase yon liy ant chak mo ak foto li.", "Draw a line from each word to its picture.") + foot())


def word_list():
    cols = [
        ("Salitasyon · Greetings", [("Bonjou", "bohn-ZHOO", "hello"), ("Bonswa", "bohn-SWAH", "good evening"), ("Kijan ou ye?", "kee-ZHAHN oo YAY", "how are you?"), ("Mèsi", "meh-SEE", "thank you"), ("Orevwa", "oh-ray-VWAH", "goodbye")]),
        ("Fanmi · Family", [("Manman", "mahn-MAHN", "mom"), ("Papa", "pah-PAH", "dad"), ("Grann", "GRAHN", "grandma"), ("Granpapa", "grahn-pah-PAH", "grandpa"), ("Frè / Sè", "FREH / SEH", "brother / sister")]),
        ("Kò · Body", [("Tèt", "TET", "head"), ("Je", "ZHAY", "eyes"), ("Bra / Men", "BRAH / MEN", "arm / hand"), ("Janm / Pye", "ZHAHM / PYAY", "leg / foot")]),
        ("Fwi ak legim · Fruits and vegetables", [("Mango", "MAHN-goh", "mango"), ("Zaboka", "zah-boh-KAH", "avocado"), ("Bannann", "bah-NAHN", "plantain"), ("Kawòt", "kah-WOHT", "carrot"), ("Mayi", "mah-YEE", "corn")]),
        ("Manje · Food", [("Soup joumou", "soop zhoo-MOO", "pumpkin soup"), ("Diri ak pwa", "dee-REE ak PWAH", "rice and beans"), ("Griyo", "gree-YOH", "fried pork"), ("Pikliz", "peek-LEEZ", "spicy slaw")]),
        ("Bèt · Animals", [("Chen / Chat", "SHEN / SHAHT", "dog / cat"), ("Poul", "POOL", "chicken"), ("Kabrit", "kah-BREET", "goat"), ("Pwason", "pwah-SOHN", "fish")]),
        ("Lakay · At home", [("Kay", "KYE", "house"), ("Pòt / Fenèt", "POHT / feh-NET", "door / window"), ("Kabann", "kah-BAHN", "bed"),
                             ("Tab / Chèz", "TAHB / SHEZ", "table / chair"), ("Saldeben", "sahl-deh-BEN", "bathroom"), ("Lavabo", "lah-vah-BOH", "sink"), ("Twalèt", "twah-LET", "toilet")]),
    ]
    return page(head("Mo pou aprann", "Words to learn", BOOK) + word_grid(cols) + tip_box() + foot())


def word_grid(cols):
    html = ""
    for t, ws in cols:
        items = "".join(f'<div style="font-size:14.5px;line-height:1.55"><b style="font-family:Fredoka;font-weight:600;font-size:16px">{k}</b> ({p}) · {e}</div>' for k, p, e in ws)
        html += f'<div><div style="font-family:Fredoka;font-weight:600;font-size:18px;margin-bottom:4px;border-bottom:2.5px solid #1a1a1a;padding-bottom:3px">{t}</div>{items}</div>'
    return f'<div style="display:grid;grid-template-columns:1fr 1fr;gap:20px 34px">{html}</div>'


def tip_box():
    return ('<div style="margin-top:24px;border:3px solid #1a1a1a;border-radius:20px;padding:16px 20px">'
            '<div style="font-family:Fredoka;font-weight:600;font-size:22px">Di l fò! / Say it out loud!</div>'
            '<div style="font-size:15px;line-height:1.45;margin-top:4px">For grown-ups: say the words out loud together while you color. '
            'Mistakes are part of learning!</div></div>')

def back_cover(title, blurb_en, blurb_ky, inside, also, art):
    lis = "".join(f"<li>{x}</li>" for x in inside)
    return page(
        f'<div style="display:flex;justify-content:space-between;align-items:flex-start">'
        f'<div style="font-family:Fredoka;font-weight:700;font-size:56px;line-height:1">{title}</div>'
        f'<svg style="width:1.6in" viewBox="0 0 200 170" xmlns="http://www.w3.org/2000/svg">{art}</svg></div>'
        + f'<p style="font-size:19px;line-height:1.5;margin:14px 0 8px">{blurb_en}</p>'
        + f'<p style="font-family:Fredoka;font-weight:600;font-size:18px;line-height:1.4;margin:0 0 22px">{blurb_ky}</p>'
        + f'<div style="border:3px solid #1a1a1a;border-radius:20px;padding:16px 22px"><div style="font-family:Fredoka;font-weight:600;font-size:20px">Inside / Anndan liv la</div>'
          f'<ul style="margin:8px 0 0;padding-left:22px;font-size:16px;line-height:1.6">{lis}</ul></div>'
        + '<div style="display:grid;grid-template-columns:1.4fr 1fr;gap:30px;margin-top:26px">'
          '<div><div style="font-family:Fredoka;font-weight:600;font-size:20px">About the author</div>'
          '<div style="font-size:15.5px;line-height:1.5;margin-top:4px">Niara Comrie is a certified Pilates instructor and the founder of Auric Movement. '
          'She makes books that help families move, play and share their culture together.</div></div>'
          f'<div><div style="font-family:Fredoka;font-weight:600;font-size:20px">Ages 3+</div><div style="font-size:15.5px;line-height:1.5;margin-top:4px">{also}</div></div></div>'
        + '<div style="position:absolute;left:0.62in;right:0.62in;bottom:0.55in;display:flex;justify-content:space-between;align-items:flex-end">'
          '<div style="font-size:14px;line-height:1.5"><b style="font-family:Fredoka;font-weight:600;font-size:17px">Auric Movement LLC</b><br>[PRICE]</div>'
          '<div style="width:2in;height:1.2in;border:2px dashed #888;display:flex;align-items:center;justify-content:center;text-align:center;font-size:12px;color:#666">Leave blank:<br>barcode area</div></div>')


def build():
    P_ = []
    P_.append(cover())
    P_.append(greetings())
    P_.append(tile_page("Fwi", "Fruits", [
        (I.mango(), "Mango", "MAHN-goh · mango"), (I.avocado(), "Zaboka", "zah-boh-KAH · avocado"), (I.plantain(), "Bannann", "bah-NAHN · plantain"),
        (I.coconut(), "Kokoye", "koh-koh-YAY · coconut"), (I.orange(), "Zoranj", "zoh-RAHNZH · orange"), (I.pineapple(), "Ananas", "ah-nah-NAHS · pineapple")],
        say("Ki fwi ou pi renmen? Koloriye l!", "Which fruit do you like best? Color it in!")))
    P_.append(tile_page("Manje Ayisyen", "Haitian food", [
        (I.soup_joumou(), "Soup joumou", "soop zhoo-MOO · pumpkin soup"), (I.rice_beans(), "Diri ak pwa", "dee-REE ak PWAH · rice and beans"), (I.fried_plantain(), "Bannann peze", "bah-NAHN peh-ZAY · fried plantain"),
        (I.griyo(), "Griyo", "gree-YOH · fried pork"), (I.pikliz(), "Pikliz", "peek-LEEZ · spicy pickled slaw"), (I.akra(), "Akra", "ah-KRAH · malanga fritters")],
        '<div class="note"><b>Soup joumou se soup endepandans lan. Nou manje l chak 1ye janvye.</b><br><i style="font-weight:600">soop zhoo-MOO say soop en-day-pahn-DAHNS lahn. noo mahn-ZHAY l SHAHK pruh-MYAY zhahn-VYAY.</i><br>Soup joumou is the independence soup. We eat it every January 1st.</div>'
        + say("Ki manje ou pi renmen? Koloriye l!", "What's your favorite dish? Color it in!")))
    P_.append(tile_page("Legim", "Vegetables", [
        (I.carrot(), "Kawòt", "kah-WOHT · carrot"), (I.tomato(), "Tomat", "toh-MAHT · tomato"), (I.corn(), "Mayi", "mah-YEE · corn"),
        (I.bean_pod(), "Pwa", "PWAH · beans"), (I.eggplant(), "Berejèn", "beh-reh-ZHEN · eggplant"), (I.cabbage(), "Chou", "SHOO · cabbage")],
        say("Ki legim ou pi renmen? Koloriye l!", "Which vegetable do you like best? Color it in!")))
    P_.append(tile_page("Lakay", "At home", [
        (I.house(), "Kay", "KYE · house"), (I.door(), "Pòt", "POHT · door"), (I.window(), "Fenèt", "feh-NET · window"),
        (I.bed(), "Kabann", "kah-BAHN · bed"), (I.table(), "Tab", "TAHB · table"), (I.chair(), "Chèz", "SHEZ · chair"),
        (I.bathtub(), "Saldeben", "sahl-deh-BEN · bathroom"), (I.sink(), "Lavabo", "lah-vah-BOH · sink"), (I.toilet(), "Twalèt", "twah-LET · toilet")],
        say("Desinen chanm ou sou do paj la!", "Draw your room on the back of this page!")))
    fam = lambda **kw: bust((100, 70), r=40, **kw)
    P_.append(tile_page("Fanmi", "Family", [
        (fam(hair="wrap", extras=("earrings",), collar="dress"), "Manman", "mahn-MAHN · mom"),
        (fam(hair="short", extras=("beard",), collar="shirt"), "Papa", "pah-PAH · dad"),
        (fam(hair="bun", extras=("glasses",), collar="dress"), "Grann", "GRAHN · grandma"),
        (fam(hair="bald", extras=("glasses", "mustache"), collar="shirt"), "Granpapa", "grahn-pah-PAH · grandpa"),
        (fam(hair="curly", face="grin"), "Frè", "FREH · brother"),
        (fam(hair="puffs", face="grin", extras=()), "Sè", "SEH · sister")],
        say("Kiyès ki nan fanmi ou? Desinen yo!", "Who is in your family? Draw them!")
        + '<div style="margin-top:16px;border:3px dashed #1a1a1a;border-radius:20px;height:1.7in"></div>'))
    P_.append(tile_page("Koulè", "Colors", [
        (I.big_heart(), "Wouj", "WOOZH · red"), (I.drop(), "Ble", "BLAY · blue"), (I.big_sun(), "Jòn", "ZHAWN · yellow"),
        (I.big_leaf(), "Vèt", "VET · green"), (I.cat_icon(), "Nwa", "NWAH · black"), (I.big_cloud(), "Blan", "BLAHN · white")],
        say("Koloriye chak foto ak koulè li!", "Color each picture in its color!")))
    P_.append(numbers())
    P_.append(body_page())
    P_.append(tile_page("Bèt", "Animals", [
        (I.dog(), "Chen", "SHEN · dog"), (I.cat_icon(), "Chat", "SHAHT · cat"), (I.chicken(), "Poul", "POOL · chicken"),
        (I.donkey(), "Bourik", "boo-REEK · donkey"), (I.goat(), "Kabrit", "kah-BREET · goat"), (I.big_fish(), "Pwason", "pwah-SOHN · fish")],
        say("Ki bri chak bèt fè? Fè bri a!", "What sound does each animal make? Make the sound!")))
    P_.append(match_page())
    P_.append(word_list())
    P_.append(back_cover(
        "Bonjou!",
        "Say hello to Kreyòl! This coloring book helps little ones learn their first Haitian Creole words, one picture at a time. Color, point, say it out loud and play together.",
        "Yon liv pou timoun aprann premye mo yo an Kreyòl, ak koulè ak plezi.",
        ["Greetings: Bonjou! Kijan ou ye?", "Family, my body, colors and numbers", "Fruits, vegetables and Haitian food", "At home and animals", "A match-it game and a word list with pronunciation"],
        "Also try <b>Respire ak Mwen / Breathe With Me</b>, a move-and-color book, and <b>Ann Jwe Foutbòl! / Let's Play Soccer!</b>",
        I.mango()))
    return doc("Bonjou! My First Kreyòl Words", P_)


if __name__ == "__main__":
    import sys
    open(sys.argv[1], "w").write(build())
