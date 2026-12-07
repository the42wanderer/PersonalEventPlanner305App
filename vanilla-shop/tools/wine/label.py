# King coconut wine: front and back labels in the manner of an old wine merchant's label. Typography and printers'
# ornament only, flat, in two inks on cream stock (warm black and king-coconut orange): no shading, no foil, no
# embossing needed. Every word is the current bottle's, unchanged.
#   python3 label.py OUTDIR FONTDIR      -> front.svg, back.svg (live text; fonts by alias, see FONTS)
import sys, os, re, math, html
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
INK, ORANGE, PAPER = '#1D1A17', '#C4622A', '#F3EADA'
BLEED = 3.0
FRONT = (85.0, 110.0)          # label sizes (mm): to confirm against the bottle and the labeller
BACK = (75.0, 95.0)
CORNER = 5.0                   # the clipped corners of the die (concave quarter circles)
n = lambda v: f'{v:.3f}'.rstrip('0').rstrip('.')
FONTS = {'Fell': 'IMFeENrm28P.ttf', 'FellIt': 'IMFeENit28P.ttf', 'FellSC': 'IMFeENsc28P.ttf', 'Pinyon': 'PinyonScript-Regular.ttf',
         'Gloock': 'gloock.ttf'}       # Gloock for the figures: IM Fell has only old-style figures (1oo%)

def t(s, x, y, size, font='Fell', fill=INK, anchor='middle', track=0.0, extra=''):
    ls = f' letter-spacing="{n(track * size)}"' if track else ''
    return (f'<text x="{n(x)}" y="{n(y)}" font-family="{font}" font-size="{n(size)}" fill="{fill}" text-anchor="{anchor}"{ls}'
            f' xml:space="preserve"{extra}>{html.escape(s, False)}</text>')

def die(w, h, inset=0.0, r=CORNER):
    """the label outline: a rectangle whose corners are cut as concave quarter circles"""
    i = inset; r = r - i if r > i else 0.01
    return (f'M{n(i + r)} {n(i)}H{n(w - i - r)}A{n(r)} {n(r)} 0 0 0 {n(w - i)} {n(i + r)}V{n(h - i - r)}'
            f'A{n(r)} {n(r)} 0 0 0 {n(w - i - r)} {n(h - i)}H{n(i + r)}A{n(r)} {n(r)} 0 0 0 {n(i)} {n(h - i - r)}'
            f'V{n(i + r)}A{n(r)} {n(r)} 0 0 0 {n(i + r)} {n(i)}Z')

def frame(w, h):
    """a heavy black rule, an orange band, a black hairline, then a row of small orange beads inside, all following the
    die's clipped corners; a diamond in each corner"""
    o = [f'<path d="{die(w, h, 2.6, CORNER + 2.6)}" fill="none" stroke="{INK}" stroke-width="0.75"/>',
         f'<path d="{die(w, h, 3.75, CORNER + 3.75)}" fill="none" stroke="{ORANGE}" stroke-width="1.2"/>',
         f'<path d="{die(w, h, 4.75, CORNER + 4.75)}" fill="none" stroke="{INK}" stroke-width="0.2"/>',
         beads(w, h, 6.0)]
    for x, y in ((6.1, 6.1), (w - 6.1, 6.1), (6.1, h - 6.1), (w - 6.1, h - 6.1)):
        o.append(diamond(x, y, 0.9, INK))
    return ''.join(o)

def beads(w, h, inset, gap=1.35, r=0.24):
    """small dots along the straight runs of a rectangle inset by `inset`, stopping short of the corners"""
    o = []; c = CORNER + inset + 1.0
    for x0, y0, x1, y1 in ((c, inset, w - c, inset), (c, h - inset, w - c, h - inset), (inset, c, inset, h - c), (w - inset, c, w - inset, h - c)):
        L = math.hypot(x1 - x0, y1 - y0); k = int(L / gap)
        for i in range(k + 1):
            u = i / k; o.append(f'<circle cx="{n(x0 + (x1 - x0) * u)}" cy="{n(y0 + (y1 - y0) * u)}" r="{r}" fill="{ORANGE}"/>')
    return ''.join(o)

def diamond(x, y, r, fill=INK):
    return f'<path d="M{n(x)} {n(y - r)}L{n(x + r * 0.62)} {n(y)}L{n(x)} {n(y + r)}L{n(x - r * 0.62)} {n(y)}Z" fill="{fill}"/>'

def ornament(x, y, half, s=1.0):
    """a printer's divider: hairlines out to either side of a diamond flanked by two dots"""
    g = 4.2 * s
    return (f'<path d="M{n(x - half)} {n(y)}H{n(x - g)}M{n(x + g)} {n(y)}H{n(x + half)}" stroke="{INK}" stroke-width="0.2"/>'
            + diamond(x, y, 1.15 * s, ORANGE)
            + f'<circle cx="{n(x - 2.3 * s)}" cy="{n(y)}" r="{n(0.42 * s)}" fill="{ORANGE}"/><circle cx="{n(x + 2.3 * s)}" cy="{n(y)}" r="{n(0.42 * s)}" fill="{ORANGE}"/>')

def seal(cx, cy, r):
    """a scalloped seal, flat orange, a paper-coloured hairline ring and a ring of dots inside its edge"""
    k = 28; pts = []
    for i in range(k * 12 + 1):
        a = i / (k * 12) * 2 * math.pi; rr = r * (1 - 0.045 * (1 - abs(math.cos(a * k / 2))) ** 0.5 * 2)
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    d = 'M' + 'L'.join(f'{n(x)} {n(y)}' for x, y in pts) + 'Z'
    o = [f'<path d="{d}" fill="{ORANGE}"/>', f'<circle cx="{n(cx)}" cy="{n(cy)}" r="{n(r * 0.80)}" fill="none" stroke="{PAPER}" stroke-width="0.22"/>']
    for i in range(36):
        a = i / 36 * 2 * math.pi; o.append(f'<circle cx="{n(cx + r * 0.71 * math.cos(a))}" cy="{n(cy + r * 0.71 * math.sin(a))}" r="0.16" fill="{PAPER}"/>')
    return ''.join(o)

def leaf_mark(cx, top, h, fill):
    """the brand's leaf mark: the top of the logo (its first 385 units), flat, in one ink"""
    s = open(f'{R}/brand/vanilla-shop-logo.svg').read(); d = re.search(r' d="([^"]+)"', s).group(1)
    subs = [p for p in re.findall(r'M[^M]+', d) if max(float(v) for v in re.findall(r'-?\d+\.?\d*', p)[1::2]) < 385]
    x0, y0, x1, y1 = 288, 4, 679, 375; sc = h / (y1 - y0)
    return (f'<path id="Leaf_mark" d="{"".join(subs)}" fill="{fill}" fill-rule="evenodd" '
            f'transform="translate({n(cx - (x0 + x1) / 2 * sc)} {n(top - y0 * sc)}) scale({n(sc)})"/>')

def front():
    w, h = FRONT; cx = w / 2; o = []
    o.append(frame(w, h))
    # the house: the leaf mark in orange, the name in spaced small capitals between hairlines
    o.append(leaf_mark(cx, 12.2, 8.6, ORANGE))
    o.append(f'<path d="M{n(cx - 27)} 23.4H{n(cx + 27)}" stroke="{INK}" stroke-width="0.2"/>')
    o.append(t('The Vanilla Shop', cx, 28.3, 4.1, 'FellSC', INK, track=0.16))
    o.append(f'<path d="M{n(cx - 27)} 30.6H{n(cx + 27)}" stroke="{INK}" stroke-width="0.2"/>')
    # the name, in an engraver's script, as large as the label allows
    o.append(t('Wine', cx + 1.0, 58.0, 31.0, 'Pinyon', INK))
    o.append(ornament(cx, 66.0, 13.0, 0.85))
    # 100% on a scalloped seal, the description in italic
    o.append(seal(cx, 79.6, 9.4))
    o.append(t('100%', cx, 81.9, 6.0, 'Gloock', PAPER))
    o.append(t('Pure king coconut water', cx, 97.0, 5.6, 'FellIt', INK))
    return w, h, ''.join(o)

def back():
    w, h = BACK; cx = w / 2; o = []
    o.append(frame(w, h))
    o.append(leaf_mark(cx, 10.6, 6.0, ORANGE))
    para = ['Experience the purity of', 'king coconut water', 'enhanced with natural', 'spices, authentic vanilla',
            'extract, and luscious fruits.']
    y = 23.6
    for l in para: o.append(t(l, cx, y, 4.0, 'Fell', INK)); y += 4.75
    y += 0.2; o.append(ornament(cx, y, 20.0, 0.75)); y += 5.0
    o.append(t('alcoholic vanilla extract', cx, y, 3.7, 'FellSC', ORANGE, track=0.06)); y += 3.0
    o.append(ornament(cx, y, 20.0, 0.75)); y += 5.8
    for l in ['Naturally smooth,', 'refreshingly tropical,', 'and crafted to', 'elevate every sip.']:
        o.append(t(l, cx, y, 4.0, 'FellIt', INK)); y += 4.75
    # the volume in a small double-ruled oval
    oy = h - 11.6
    o.append(f'<ellipse cx="{n(cx)}" cy="{n(oy)}" rx="10.5" ry="4.6" fill="none" stroke="{INK}" stroke-width="0.45"/>'
             f'<ellipse cx="{n(cx)}" cy="{n(oy)}" rx="9.4" ry="3.6" fill="none" stroke="{INK}" stroke-width="0.15"/>')
    o.append(t('750ml', cx, oy + 1.25, 3.6, 'Gloock', INK, track=0.02))
    return w, h, ''.join(o)

def svg(w, h, body, title, fontdir=None, cut=True):
    css = ''
    if fontdir: css = '<defs><style>' + ''.join(f"@font-face{{font-family:{k};src:url(file://{fontdir}/{v})}}" for k, v in FONTS.items()) + '</style></defs>'
    b = BLEED
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{n(w + 2 * b)}mm" height="{n(h + 2 * b)}mm" viewBox="{n(-b)} {n(-b)} {n(w + 2 * b)} {n(h + 2 * b)}">'
            f'<title>{title}</title>{css}<rect id="Paper" x="{n(-b)}" y="{n(-b)}" width="{n(w + 2 * b)}" height="{n(h + 2 * b)}" fill="{PAPER}"/>'
            f'<g id="Label">{body}</g>' + (f'<path id="Cut_line" d="{die(w, h)}" fill="none" stroke="#EC008C" stroke-width="0.2"/>' if cut else '') + '</svg>')

if __name__ == '__main__':
    out, fontdir = sys.argv[1], sys.argv[2]; os.makedirs(out, exist_ok=True)
    for name, fn in (('front', front), ('back', back)):
        w, h, body = fn(); open(f'{out}/{name}.svg', 'w', encoding='utf-8').write(svg(w, h, body, f'King coconut wine, {name} label', fontdir))
    print('ok')
