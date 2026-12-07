# Handoff: The Vanilla Shop, king coconut wine label (Christmas)

Start here. This folder is self-contained: brief, client directives, brand guidelines, the logo, every font, the
source that draws the label, the current design and its print files, the earlier rounds and why they changed, and
the client's references.

Read in this order:
1. This file: the brief and where it stands.
2. `DIRECTIVES.md`: how this client wants to be worked with, and what they've rejected. **Read before designing.**
3. `BRAND-GUIDELINES.md`: the brand: logo, colour, type, voice, labelling law, file conventions.

## The brief

A premium label for **The Vanilla Shop's "Wine"**: a drink of king coconut water with spices, vanilla extract and
fruit, in a 750 ml green Bordeaux bottle, sold for **Christmas**.

- **Text:** use the current bottle's text **exactly, word for word** (`references/current-bottle-*.webp`):
  - Front: **The Vanilla Shop** (logo) · **Wine** · **100%** · **Pure king coconut water**
  - Back: **Experience the purity of king coconut water enhanced with natural spices, authentic vanilla extract,
    and luscious fruits.** · **alcoholic vanilla extract** · **Naturally smooth, refreshingly tropical, and crafted
    to elevate every sip.** · **750ml**
- **Format:** **one wraparound label**, like the current bottle's, not separate front and back labels.
- **Look:** vintage, old-world, premium. It need not match the rest of the range.
- **Print:** it must look good as **plain print**, with no foil or embossing.
- **Colour:** the chosen direction is **Christmas red on cream**, after the two references in
  `references/chosen-direction-red-on-cream.png` (Miró vermouth and Quevedo Alegra).

## Where it stands: round 3 (current), for client review

`current-design/`:

| File | What |
|---|---|
| `wine-xmas-wrap_EDITABLE.svg` | Illustrator master. All text live: one object per line; the arched "The Vanilla Shop" is type on a path. |
| `wine-xmas-wrap_PRINT.pdf` | 231 × 106 mm (225 × 100 trim + 3 mm bleed), fonts embedded |
| `wine-xmas-wrap_CUTLINE.pdf` | The 225 × 100 mm cut, magenta, same position |
| `previews/` | The flat label, and the bottle from the front, the back and the side |

**The design:**
- **One ink:** Christmas red #8E1B22 on cream stock #F2E9DA.
- **Pattern:** an all-over, dense scrolling vine in a ~35% tint of the same red: leaves and tendrils, holly and
  berries, vanilla flowers, king-coconut bunches, palm fronds and stars. Flat outlines, **no shading**.
- **Windows:** two cream oval windows knocked out of the pattern, each with a heavy rule, a hairline and a ring of
  dots.
- **Front window:** "The Vanilla Shop" arched in IM Fell small capitals, the leaf mark, **Wine** large in Gloock, a
  star rule, *Pure king coconut water* in IM Fell Italic, and 100% reversed out of a red roundel.
- **Back window:** the description in IM Fell roman and italic, *alcoholic vanilla extract* in small capitals between
  star rules, and 750ml.
- **Wrap geometry:** front and back are half the bottle's circumference (235.6 mm) apart, so the seam falls on the
  side.

**Not yet confirmed by the client.** Their last feedback, which drove this round: "make it look more premium, it
feels plain", "the white and orange isn't a good colour scheme", "this is for Christmas, so this red style would be
nice".

## Earlier rounds (`earlier-rounds/`) and why they changed

1. **Shaded copperplate engraving of a king coconut.** Abandoned. The client: "don't use that shaded art style at
   all". No image of it is kept.
2. **Separate front and back labels** (`round1-separate-labels-bottle.png`). Typographic vintage, black and orange
   with a beaded frame. Rejected: it should be **one wraparound label**.
3. **Orange-and-black wraparound** (`round2-orange-wrap-*.jpg`). Rejected: "plain"; the white and orange scheme
   didn't work.

## Rebuilding

The label is drawn in code (Python) and rendered with Chromium via Playwright (Node).

```
pip install shapely uharfbuzz fonttools pillow numpy
npm i playwright            # Chromium for rendering
python3 tools/wine/xmas.py OUT fonts                     # -> OUT/xmas.svg (fonts referenced from ./fonts)
python3 tools/render/render.py OUT 8 xmas               # -> OUT/xmas.png at 8 px/mm (edit the shot.mjs path inside)
```

- **`tools/wine/xmas.py`:** the current design. Motifs, pattern, windows, text. Every size is in mm.
- **`tools/wine/label.py`:** shared helpers (`t()` for live text, `leaf_mark()`, `seal()`, `die()`) and the font
  table `FONTS`. Earlier rounds: `label.py` (round 1), `wrap.py` (round 2).
- **`tools/wine/bottle_mock.py`:** wraps a flat label PNG onto a 750 ml Bordeaux bottle. `face=` sets which point
  of the label faces the viewer.
- **`tools/handover/svgmaster.py`:** turns a layout SVG into an Illustrator master. Live text, PostScript font
  names, lines placed by their left edge, Sinhala and Tamil outlined with hidden live twins, placeholders to a
  `TO_FILL` layer. `copysheet.py` writes a text spreadsheet.
- **`tools/render/`:** `shot.mjs` (SVG/HTML to PNG), `printpdf.mjs` (HTML to PDF at mm size), `render.py`. Their
  absolute paths point at the original machine: adjust them.

## Open questions for the client

- **Bottle:** measure its circumference at the label. The 225 mm width assumes 75 mm across; keep a 5–10 mm gap.
- **"alcoholic vanilla extract":** it stands alone and reads like a note. Is it "Contains alcoholic vanilla
  extract"?
- **Legal text:** an alcoholic drink in Sri Lanka will need strength (% vol), the bottler's name and address,
  batch/MFD/EXP, excise and health statements, and probably Sinhala and Tamil (see
  `research/label-text-rules.md`). None of this is on the current bottle. There is room beside the windows.
- **Logo:** the logo is a traced mock-up. Ask for the master file.
