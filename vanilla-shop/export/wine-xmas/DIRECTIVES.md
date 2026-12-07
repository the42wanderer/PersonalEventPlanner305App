# Directives: working with this client

Learned over many rounds of packaging for The Vanilla Shop: the tea boxes, extract bottles, jars, soap boxes,
pouches, candles, the Christmas hamper and this wine. Follow these.

## Standard

- **Premium, never childish or clip-art.** "Don't give me schoolgirl shit." Simple icon-like motifs, cute
  illustrations and generic leaf patterns have all been rejected as childish.
- **Think like a packaging designer, not a web or UI designer.** Judge the design on the object: a mock-up on the
  bottle or box, and the label at **actual print size**, not only enlarged.
- **It must work as plain print.** No foil, embossing or varnish to rescue it. Foil can be offered as an upgrade,
  never relied on.
- **Look at the references the client sends** and match their level: premium wine labels, Miró, Alegra, Fortnum &
  Mason, Guerlain.

## Art

- **No shaded engraving or rendered illustration.** "Don't use that shaded art style at all." Attempts at
  copperplate shading (coconuts, pods, orchids) were rejected.
- **What works instead:** typography, printers' ornament, flat outline motifs and flat colour.
- **Flat painted art (the soft watercolour vanilla flowers on the bottles) is accepted** for the extract and jar
  range.
- When building on someone else's design (the client once supplied another AI's SVG), **improve and add to it;
  don't replace it with your own** unless asked.

## Text

- **Use the client's text exactly.** Don't rewrite, add or drop copy unless asked. Flag anything odd as a question
  instead.
- **Check every line.** Spelling, consistency, the legal minimum sizes, and no line touching another. "Make sure the
  text is proper."
- **Translations:**
  - Sinhala must be checked for connotations. කුඩු (powder) is drug slang; use පිටි.
  - Mark all translations for a native-speaker check.
- **Small labels:** don't wedge big stacked blocks of Sinhala or Tamil into a layout. Set them as one quiet line
  where possible; the client pointed to a competitor's jar as the standard.

## Files (the client's designer finishes them in Illustrator)

- **Text must stay live and editable.** One text object per line, never split word by word. Name fonts by their
  PostScript names. This was a real problem on earlier deliveries; check it every time.
- **Sinhala and Tamil:** HarfBuzz-shaped outlines, each with a live twin in a hidden layer.
- **Placeholders:** anything unknown (barcodes, dates, prices, ingredients) goes on a `TO_FILL` layer. Never invent
  data.
- **Handover format:** one folder per product, in the same layout every time:
  - `1_EDITABLE` (SVG masters);
  - `2_PRINT` (PDF with 3 mm bleed, fonts embedded);
  - `3_CUTLINE`;
  - `previews`;
  - `fonts`;
  - a copy sheet (xlsx);
  - a README.
- **Before sending:** verify the masters against the artwork (render both and diff them), and read the text back
  out of the PDFs.

## Process

- **Test elements alone** before assembling a whole layout.
- **Show the result in context:** a mock-up and actual size.
- **Don't ruin approved layouts** when adding something. Change the minimum, and say exactly what moved.
- **Offer a clear recommendation,** and a small set of genuinely different options only when the choice is the
  client's to make.
- **Be direct about mistakes.** Fix them; don't defend them.
