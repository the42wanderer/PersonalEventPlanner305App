# King coconut wine: one wraparound label, as on the current bottle. Typography and printers' ornament only, flat,
# in two inks on cream stock. Every word is the current bottle's, unchanged.
#
# The wrap: 225 x 100 mm on a 750 ml Bordeaux bottle (body 75 mm across, 235.6 mm round), so the ends meet with a
# ~10 mm gap. The front panel is centred a quarter of the way along and the description three quarters along: they
# face opposite ways, and the seam falls on the bottle's side, away from both. Orange bands with a knocked-out pattern
# run round the top and bottom; between the panels stand two ornamental pilasters.
#   python3 wrap.py OUTDIR FONTDIR
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from label import t, die, diamond, ornament, seal, leaf_mark, beads, INK, ORANGE, PAPER, FONTS, n
W, H, BLEED = 225.0, 100.0, 3.0
CIRC = math.pi * 75.0
FX = W / 4 + 2.0                 # the front panel's centre
BX = FX + CIRC / 2               # the back panel's centre, opposite
BAND = 7.0                       # the orange bands, top and bottom

def band(y0, flip=False):
    """an orange band right round the bottle with a running pattern knocked out of it (diamonds between pairs of
    dots, in paper colour), a black rule and a hairline on its inner side"""
    o = [f'<rect x="{-BLEED}" y="{n(y0)}" width="{n(W + 2 * BLEED)}" height="{BAND}" fill="{ORANGE}"/>']
    cy = y0 + BAND / 2; step = 6.0; x = -BLEED + step / 2
    while x < W + BLEED:
        o.append(diamond(x, cy, 1.45, PAPER))
        for dx in (-1.85, 1.85): o.append(f'<circle cx="{n(x + dx)}" cy="{n(cy)}" r="0.42" fill="{PAPER}"/>')
        o.append(f'<circle cx="{n(x + step / 2)}" cy="{n(cy)}" r="0.22" fill="{PAPER}"/>')
        x += step
    edge = y0 + BAND if not flip else y0
    s = 1 if not flip else -1
    o.append(f'<path d="M{-BLEED} {n(edge + s * 0.9)}H{n(W + BLEED)}" stroke="{INK}" stroke-width="0.6"/>')
    o.append(f'<path d="M{-BLEED} {n(edge + s * 1.9)}H{n(W + BLEED)}" stroke="{INK}" stroke-width="0.18"/>')
    return ''.join(o)

def cartouche(cx, top, w, h):
    """the panel frame: a heavy rule, an orange band and a hairline following a clipped-corner outline, a row of
    beads inside, a diamond in each corner"""
    x0 = cx - w / 2; g = f'<g transform="translate({n(x0)} {n(top)})">'
    r = 4.0
    g += f'<path d="{die(w, h, 0, r)}" fill="{PAPER}" stroke="{INK}" stroke-width="0.75"/>'
    g += f'<path d="{die(w, h, 1.15, r + 1.15)}" fill="none" stroke="{ORANGE}" stroke-width="1.2"/>'
    g += f'<path d="{die(w, h, 2.15, r + 2.15)}" fill="none" stroke="{INK}" stroke-width="0.2"/>'
    for x, y in ((3.5, 3.5), (w - 3.5, 3.5), (3.5, h - 3.5), (w - 3.5, h - 3.5)): g += diamond(x, y, 0.9, INK)
    return g + '</g>'

def pilaster(x, y0, y1):
    """a vertical ornament between the panels: a hairline column with diamonds and dots strung along it"""
    o = [f'<path d="M{n(x)} {n(y0)}V{n(y1)}" stroke="{INK}" stroke-width="0.2"/>',
         f'<path d="M{n(x - 1.2)} {n(y0)}V{n(y1)}M{n(x + 1.2)} {n(y0)}V{n(y1)}" stroke="{INK}" stroke-width="0.12"/>']
    k = 9;
    for i in range(k):
        y = y0 + 4 + (y1 - y0 - 8) * i / (k - 1)
        o.append(f'<rect x="{n(x - 2.2)}" y="{n(y - 1.8)}" width="4.4" height="3.6" fill="{PAPER}"/>')
        o.append(diamond(x, y, 1.6 if i % 2 == 0 else 1.0, ORANGE if i % 2 == 0 else INK))
    return ''.join(o)

def front(cx):
    o = []; top, h, w = 15.5, 69.0, 72.0
    o.append(cartouche(cx, top, w, h))
    o.append(leaf_mark(cx, top + 5.0, 7.6, ORANGE))
    o.append(f'<path d="M{n(cx - 25)} {n(top + 14.8)}H{n(cx + 25)}" stroke="{INK}" stroke-width="0.2"/>')
    o.append(t('The Vanilla Shop', cx, top + 19.5, 3.9, 'FellSC', INK, track=0.16))
    o.append(f'<path d="M{n(cx - 25)} {n(top + 21.6)}H{n(cx + 25)}" stroke="{INK}" stroke-width="0.2"/>')
    o.append(t('Wine', cx + 1.0, top + 43.5, 26.0, 'Pinyon', INK))
    o.append(ornament(cx, top + 49.0, 12.0, 0.8))
    o.append(t('Pure king coconut water', cx, top + 63.0, 4.9, 'FellIt', INK))
    # 100% on a seal, overlapping the cartouche's lower edge
    o.append(seal(cx, top + h + 2.2, 7.4))
    o.append(t('100%', cx, top + h + 3.55, 3.7, 'Gloock', PAPER))
    return ''.join(o)

def back(cx):
    o = []; top, h, w = 15.5, 69.0, 66.0
    o.append(cartouche(cx, top, w, h))
    y = top + 9.0
    for l in ['Experience the purity of', 'king coconut water', 'enhanced with natural', 'spices, authentic vanilla', 'extract, and luscious fruits.']:
        o.append(t(l, cx, y, 3.85, 'Fell', INK)); y += 4.55
    y += 0.1; o.append(ornament(cx, y, 19.0, 0.72)); y += 4.8
    o.append(t('alcoholic vanilla extract', cx, y, 3.55, 'FellSC', ORANGE, track=0.06)); y += 3.0
    o.append(ornament(cx, y, 19.0, 0.72)); y += 5.6
    for l in ['Naturally smooth,', 'refreshingly tropical,', 'and crafted to', 'elevate every sip.']:
        o.append(t(l, cx, y, 3.85, 'FellIt', INK)); y += 4.55
    oy = top + h + 2.2
    o.append(f'<ellipse cx="{n(cx)}" cy="{n(oy)}" rx="10.0" ry="4.3" fill="{PAPER}" stroke="{INK}" stroke-width="0.45"/>'
             f'<ellipse cx="{n(cx)}" cy="{n(oy)}" rx="8.9" ry="3.3" fill="none" stroke="{INK}" stroke-width="0.15"/>')
    o.append(t('750ml', cx, oy + 1.2, 3.5, 'Gloock', INK, track=0.02))
    return ''.join(o)

def label():
    o = [band(0.0), band(H - BAND, flip=True)]
    mid = (FX + BX) / 2
    o.append(pilaster(mid, 12.5, H - 12.5))
    o.append(front(FX)); o.append(back(BX))
    return ''.join(o)

def svg(fontdir=None, cut=True, bleed=True):
    css = ('<defs><style>' + ''.join(f"@font-face{{font-family:{k};src:url(file://{fontdir}/{v})}}" for k, v in FONTS.items())
           + '</style></defs>') if fontdir else ''
    b = BLEED
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{n(W + 2 * b)}mm" height="{n(H + 2 * b)}mm" viewBox="{n(-b)} {n(-b)} {n(W + 2 * b)} {n(H + 2 * b)}">'
            f'<title>King coconut wine, wraparound label, {W:g} x {H:g} mm, 3 mm bleed</title>{css}'
            f'<rect id="Paper" x="{n(-b)}" y="{n(-b)}" width="{n(W + 2 * b)}" height="{n(H + 2 * b)}" fill="{PAPER}"/>'
            f'<g id="Label">{label()}</g>'
            + (f'<rect id="Cut_line" width="{n(W)}" height="{n(H)}" fill="none" stroke="#EC008C" stroke-width="0.2"/>' if cut else '') + '</svg>')

if __name__ == '__main__':
    out, fontdir = sys.argv[1], sys.argv[2]; os.makedirs(out, exist_ok=True)
    open(f'{out}/wrap.svg', 'w', encoding='utf-8').write(svg(fontdir)); print('ok', FX, BX)
