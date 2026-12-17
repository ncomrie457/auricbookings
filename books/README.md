# Auric Movement coloring books

Print-ready PDFs (US Letter, 8.5 × 11 in, all fonts embedded, every picture is vector line art):

| File | Pages |
| --- | --- |
| `Bonjou_My_First_Kreyol_Words.pdf` | 14 |
| `Respire_ak_Mwen_Breathe_With_Me.pdf` | 8 |
| `Ann_Jwe_Foutbol_Lets_Play_Soccer.pdf` | 18 (new) |

## Still to fill in before printing

- Back covers: `[YOUR WEBSITE] · [YOUR INSTAGRAM]` and `[PRICE]`.
- Bonjou "Mo pou aprann" page: the box marked "Audio code goes here" is where the audio code image goes.
- Have a native Kreyòl speaker read the new soccer book's sentences and pronunciations once.

## Rebuilding

Everything is drawn from code in `src/` (`kit.py` people and scenery, `icons.py` picture cards,
one file per book). After changing a word or a drawing:

```bash
books/src/build.sh
```

Needs Python 3, Node and Playwright's Chromium.

## Fonts

Fredoka and Nunito, both under the SIL Open Font License 1.1 (free for commercial use and
embedding). License texts are in `src/fonts/`.
