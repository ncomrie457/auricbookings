"""Page templates shared by the three books."""
import base64, os
from kit import *

HERE = os.path.dirname(os.path.abspath(__file__))


def _font(name):
    with open(os.path.join(HERE, "fonts", name), "rb") as fh:
        return base64.b64encode(fh.read()).decode()


def css():
    faces = ""
    for fam in ("Fredoka", "Nunito"):
        for sub, rng in (("latin", "U+0000-00FF, U+0131, U+0152-0153, U+02BB-02BC, U+02C6, U+02DA, U+02DC, U+2000-206F, U+2212"),
                         ("latin-ext", "U+0100-02BA, U+02BD-02C5, U+02C7-02CC, U+02CE-02D7, U+02DD-02FF, U+1E00-1E9F")):
            faces += (f"@font-face{{font-family:'{fam}';font-weight:300 900;src:url(data:font/woff2;base64,{_font(f'{fam}-{sub}.woff2')}) format('woff2');"
                      f"unicode-range:{rng};}}\n")
    return faces + """
@page { size: 8.5in 11in; margin: 0; }
* { box-sizing: border-box; }
html, body { margin: 0; padding: 0; }
body { font-family: 'Nunito', sans-serif; color: #1a1a1a; -webkit-print-color-adjust: exact; }
.page { width: 8.5in; height: 11in; padding: 0.55in 0.62in 0.5in; position: relative; overflow: hidden;
        page-break-after: always; break-after: page; display: flex; flex-direction: column; }
.page:last-child { page-break-after: auto; break-after: auto; }
.head { display: flex; justify-content: space-between; align-items: flex-start; margin-bottom: 14px; }
.head h1 { font-family: 'Fredoka'; font-weight: 600; font-size: 50px; line-height: 0.95; margin: 0; letter-spacing: -0.5px; }
.head .sub { font-size: 19px; font-weight: 600; margin-top: 4px; }
.head .book { font-family: 'Fredoka'; font-weight: 600; font-size: 12.5px; text-align: right; line-height: 1.25; margin-top: 6px; }
.frame { border: 3.5px solid #1a1a1a; border-radius: 24px; overflow: hidden; background: #fff; }
.frame svg, .tile svg { display: block; width: 100%; height: auto; }
.say { margin-top: 16px; }
.say .ky { font-family: 'Fredoka'; font-weight: 600; font-size: 25px; line-height: 1.25; }
.say .en { font-size: 19px; font-weight: 500; line-height: 1.35; margin-top: 4px; }
.note { margin-top: 14px; font-size: 15px; line-height: 1.4; }
.note b { font-family: 'Fredoka'; font-weight: 600; }
.grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 14px; }
.tile { border: 3px solid #1a1a1a; border-radius: 20px; padding: 8px 8px 12px; text-align: center; }
.tile .w { font-family: 'Fredoka'; font-weight: 600; font-size: 27px; line-height: 1; margin-top: 2px; }
.tile .p { font-size: 12.5px; font-weight: 600; margin-top: 5px; line-height: 1.25; }
.foot { position: absolute; left: 0.62in; right: 0.62in; bottom: 0.45in; display: flex; justify-content: space-between;
        align-items: flex-end; font-size: 14px; font-weight: 700; }
.foot .line { display: inline-block; width: 2.4in; border-bottom: 2px solid #1a1a1a; margin-left: 6px; transform: translateY(-3px); }
.foot .brand { font-family: 'Fredoka'; font-weight: 500; font-size: 12px; }
.spacer { flex: 1; }
.say .pr { font-size: 15px; font-weight: 600; font-style: italic; margin-top: 3px; letter-spacing: 0.2px; }
.head .pr { font-style: italic; }
.compact .tile svg { width: 84%; margin: 0 auto; }
.compact .grid { gap: 12px; }
"""


def head(title, sub, book):
    from pron import TITLES
    if title in TITLES:
        sub = f'<span class="pr">{TITLES[title]}</span> · {sub}'
    return (f'<div class="head"><div><h1>{title}</h1><div class="sub">{sub}</div></div>'
            f'<div class="book">{book}</div></div>')


def foot(brand="Auric Movement"):
    return (f'<div class="foot"><div>Non mwen / My name:<span class="line"></span></div>'
            f'<div class="brand">{brand}</div></div>')


def page(inner, cls=""):
    return f'<section class="page {cls}">{inner}</section>'


def tiles(items, book):
    """items: list of (svg_content, word, pron_english)"""
    cells = ""
    for art, word, pron in items:
        cells += f'<div class="tile">{svg(art, 200, 170)}<div class="w">{word}</div><div class="p">{pron}</div></div>'
    return f'<div class="grid">{cells}</div>'


def say(ky, en):
    from pron import SENTENCES
    pr = f'<div class="pr">{SENTENCES[ky]}</div>' if ky in SENTENCES else ""
    return f'<div class="say"><div class="ky">{ky}</div>{pr}<div class="en">{en}</div></div>'


def scene(content, w=600, h=520, extra_top=70):
    """Scenes are drawn on a 600 x 520 stage; extra sky is added on top so the frame fills the page
    (a negative extra_top trims the top instead)."""
    return f'<div class="frame">{svg(g(content, f"translate(0 {extra_top})"), w, h + extra_top)}</div>'


def doc(title, pages, extra_css=""):
    return (f'<!DOCTYPE html><html lang="ht"><head><meta charset="utf-8"><title>{title}</title>'
            f'<style>{css()}{extra_css}</style></head><body>{"".join(pages)}</body></html>')


def label(c, word, sub="", anchor="middle", size=24):
    out = (f'<text x="{f(c[0])}" y="{f(c[1])}" font-family="Fredoka" font-weight="600" font-size="{size}" '
           f'text-anchor="{anchor}" fill="{INK}">{word}</text>')
    if sub:
        out += (f'<text x="{f(c[0])}" y="{f(c[1] + size * 0.72)}" font-family="Nunito" font-weight="600" font-size="{size * 0.5}" '
                f'text-anchor="{anchor}" fill="{INK}">{sub}</text>')
    return out


def leader(a, b):
    return (f'<path d="M{P(a)} L{P(b)}" stroke="{INK}" stroke-width="2.4" stroke-dasharray="3 6" stroke-linecap="round" fill="none"/>'
            + dot(b, 4))
