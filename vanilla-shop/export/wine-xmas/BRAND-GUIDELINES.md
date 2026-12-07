# The Vanilla Shop: brand guidelines (working)

Compiled from the approved packaging, autumn 2026. The Vanilla Shop sells Sri Lankan vanilla and vanilla products:
extracts, paste, powder, syrup, teas, soaps, candles and gift hampers. It is marketed by Agroventures Exports (Pvt)
Ltd, Colombo.

## Logo (`brand/`)

- **`vanilla-shop-logo.svg`:** the stacked lockup: the leaf mark, THE, VANILLA, and *shop* in script. Single colour,
  evenodd fill, viewBox 933 × 963. `-cream.svg` is the same lockup in cream, for dark grounds.
- **`vanilla-shop-leaf-mark.svg`:** the leaf mark alone (the top of the lockup), for small spaces and as an
  ornament.
- **Colour:** always one flat colour, the product's ink or cream. Never outlined, never on a busy ground without a
  clear panel.
- **Size:** at least 8 mm wide for the lockup, 4 mm for the mark.
- **The logo here is a traced mock-up.** Replace it with the client's master before print.

## Voice

- **Line:** "Savor the calm." (American spelling, as used on the products).
- **Tone:** calm, warm, factual. Origin over hype: hand-pollinated vanilla from Kandy, Matale and Nuwara Eliya.
- **Claims:** avoid unsubstantiated ones ("100% natural", "own farms", "anti-ageing") unless the client confirms
  them.

## Colour: the range

Each product has its own ground colour; the type sits on cream.

| Product | Colour | Hex |
|---|---|---|
| No. 01 Vanilla Extract, with alcohol | Vermilion | #B83A24 |
| No. 02 Vanilla Extract, alcohol-free | Honey | #C98A22 |
| No. 03 Vanilla Syrup | Green | #2F5A33 |
| No. 04 Vanilla Paste | Burnt caramel (+ a scatter of seeds) | #9A5126 |
| No. 05 Vanilla Powder | Ash (+ fine dusting), pod-brown type #3F2A1E | #BDAE9E |
| Vanilla Tea boxes | Plum | #3B1631 |
| Tea pouches | Deep green ink on a dusk paper ground | #143A1D |
| Christmas hamper | Garnet with champagne gold | #751F2B / #C9A76A |
| **Christmas wine** | **Christmas red on cream, one ink** | **#8E1B22 / #F2E9DA** |
| Range cream (labels) | — | #F7EFDC |

Colours are chosen from what the product is and holds (paste: the light in a dark glossy paste; powder: the powder
lightened). They are RGB design values: convert to CMYK or spot with the printer's profile, and proof.

## Type

| Use | Face | Notes |
|---|---|---|
| Product names, headings | **Instrument Serif Italic** | The brand face (OFL). "Vanilla", "Tea", "Vanilla Extract". |
| Body, small text | **Geist** Regular / Bold | OFL. Legal text at ≥ 2.85 mm type (1.5 mm x-height). |
| Spaced small capitals | **Archivo Expanded** | OFL. Labels such as SPECIES and MFD. |
| Tea boxes only | Roc Grotesk / Roc Grotesk Wide | Adobe Fonts (licensed); not in this folder. |
| Sinhala / Tamil names | **Noto Serif Sinhala Bold / Noto Serif Tamil Bold** | Bold, letters 3 mm high on the printed label. |
| Sinhala / Tamil small text | Noto Sans Sinhala / Tamil Medium | |
| **Wine (special edition)** | **IM Fell English** (roman, italic, SC), **Gloock** (Wine, figures), **Pinyon Script** | Vintage register for this one product. IM Fell has old-style figures only: set figures in Gloock. |

All the faces above except Roc are in `fonts/` (SIL Open Font License).

## Labelling law (Sri Lanka): summary

Full notes are in `research/label-text-rules.md`. Not legal advice: confirm with the Food Control Administration
Unit, and the excise authorities for alcohol.

- **Common name:** bold, on the main panel in two of Sinhala, Tamil and English, the third on any panel. Letters at
  least 3 mm high (x-height for lowercase).
- **Net contents:** bold on the main panel; 1.5 mm up to 120 cm², 3 mm above.
- **Ingredients, maker's name and address:** letters at least 1.5 mm high.
- **Dates:** bold, at least 1.5 mm. The expiry date in two languages.
- **Batch abbreviations,** as on the tea pack on sale:
  - MRP: උ.සි.මි.රු. / விலைரூபா
  - MFD: නි.දි. / பொ.செ திகதி
  - EXP: කා.ඉ.දි. / மு.திகதி
  - B.N.: කා.අ. / தொகுதி இல
- **Maker:** the address differs between products. Bottles and jars: Agroventuresexports (Pvt) Ltd, Level 26, East
  Tower, World Trade Center, Echelon Square, Colombo. Tea and soap: Agro Ventures Exports (Pvt) Ltd, No. 48, Sir
  Marcus Fernando Mawatha, Colombo 07. The client is to confirm one.

## Production conventions

- **Bleed:** 3 mm on every label and box.
- **Cut lines:** magenta (#EC008C), on a layer that does not print.
- **Masters:** SVG for Illustrator, with live text. One text object per line, fonts by PostScript name, centred
  lines placed by their left edge.
- **Sinhala and Tamil:** outlines, with live twins in a hidden layer `Sinhala_Tamil_live_text`.
- **Placeholders:** on a `TO_FILL` layer. Unknown data is never invented.
- **Stock:** uncoated cream or ivory for the vintage labels; wet-strength for bottles that meet ice.
