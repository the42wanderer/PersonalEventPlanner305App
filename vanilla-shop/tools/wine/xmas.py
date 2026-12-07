# King coconut wine, Christmas: one wraparound label in a single Christmas red on cream, after the red-on-cream wine
# labels (an all-over pattern behind, the name large in front). The pattern is a pale tint of the same red, so the
# label prints with ONE ink on cream stock. Motifs are flat outlines (no shading): holly, berries, stars, the vanilla
# flower, the king coconut and its palm frond. Every word is the current bottle's, unchanged.
#   python3 xmas.py OUTDIR FONTDIR
import sys, os, math, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from label import t, leaf_mark, FONTS, n
W, H, BLEED = 225.0, 100.0, 3.0
CIRC = math.pi * 75.0
FX = W / 4 + 2.0; BX = FX + CIRC / 2
RED, TINT, PAPER = '#8E1B22', '#DDADA4', '#F2E9DA'     # the ink; the ink at about 35%; the stock

# ---------- motifs: outline paths drawn round (0, 0), about 10 mm across ----------
def P(pts, close=True):
    return 'M' + 'L'.join(f'{n(x)} {n(y)}' for x, y in pts) + ('Z' if close else '')
def holly(s=1.0):
    """a holly leaf: sharp points with concave scallops between them, a midrib"""
    wf = lambda u: 2.4 * math.sin(math.pi * u) ** 0.75
    tips = [0.12, 0.32, 0.52, 0.72, 0.9]
    def side(sd):
        d = ''; prev = (0.0, 0.0)
        for u in tips + [1.0]:
            tip = ((u - 0.5) * 11, sd * (wf(u) * 1.18 if u < 1 else 0)) if u < 1 else (5.5, 0)
            um = (prev[0] / 11 + 0.5 + u) / 2; mid = ((um - 0.5) * 11, sd * wf(um) * 0.55)
            d += f'Q{n(mid[0] * s)} {n(mid[1] * s)} {n(tip[0] * s)} {n(tip[1] * s)}'; prev = tip
        return d
    top = f'M{n(-5.5 * s)} 0' + side(1); bot = side(-1)
    # bottom side runs tip to base: rebuild reversed
    pts = []; prev = (-5.5, 0.0)
    return (f'<path d="{top}" fill="{PAPER}"/><path d="M{n(-5.5 * s)} 0{bot}" fill="{PAPER}"/>'
            f'<path d="M{n(-6.6 * s)} {n(0.3 * s)}L{n(5.0 * s)} 0"/>')
def leaf(L=7.0, Wd=2.4):
    """a pointed leaf along +x from the origin, with a midrib"""
    pts = [(u * L, Wd / 2 * math.sin(math.pi * u) ** 0.8) for u in [i / 24 for i in range(25)]]
    pts += [(x, -y) for x, y in reversed(pts)]
    return f'<path d="{P(pts)}" fill="{PAPER}"/><path d="M0 0L{n(L * 0.85)} 0"/>'
def berries(s=1.0):
    return ''.join(f'<circle cx="{n(x * s)}" cy="{n(y * s)}" r="{n(1.15 * s)}" fill="{TINT}" stroke="none"/>' for x, y in ((0, 0), (2.1, 0.9), (0.9, 2.1)))
def star(s=1.0, k=5, inner=0.42):
    pts = [((1 if i % 2 == 0 else inner) * 3.2 * s * math.sin(i * math.pi / k), -(1 if i % 2 == 0 else inner) * 3.2 * s * math.cos(i * math.pi / k)) for i in range(2 * k)]
    return f'<path d="{P(pts)}"/>'
def flower(s=1.0):
    """the vanilla flower front-on: five pointed tepals and the trumpet lip as a ring"""
    o = ''
    for i in range(5):
        a = i * 2 * math.pi / 5 - math.pi / 2; pts = []
        for j in range(25):
            u = j / 24; r = 1.4 + 4.0 * u; w = 1.15 * math.sin(math.pi * u) ** 0.7
            pts.append((r, w))
        pts += [(r, -w) for r, w in reversed(pts)]
        o += f'<path d="{P([(s * (r * math.cos(a) - w * math.sin(a)), s * (r * math.sin(a) + w * math.cos(a))) for r, w in pts])}"/>'
    return o + f'<circle r="{n(1.5 * s)}"/><circle r="{n(0.6 * s)}"/>'
def coconut(s=1.0):
    """a bunch of three king coconuts on a short stalk, the front one over the back two"""
    def nut(cx, cy, r):
        pts = [(cx + r * math.sin(a_), cy - r * 1.18 * math.cos(a_) * (1 + 0.08 * math.cos(a_))) for a_ in [i / 48 * 2 * math.pi for i in range(48)]]
        cap = f'<path d="M{n(cx - r * 0.45)} {n(cy - r * 1.08)}Q{n(cx)} {n(cy - r * 0.62)} {n(cx + r * 0.45)} {n(cy - r * 1.08)}"/>'
        return f'<path d="{P(pts)}" fill="{PAPER}"/>' + cap
    o = f'<path d="M{n(0)} {n(-5.8 * s)}Q{n(0.6 * s)} {n(-7.6 * s)} {n(2.0 * s)} {n(-8.4 * s)}"/>'
    return o + nut(-2.0 * s, -0.6 * s, 2.3 * s) + nut(2.0 * s, -0.6 * s, 2.3 * s) + nut(0, 1.4 * s, 2.5 * s)
def frond(s=1.0):
    """a palm frond: a curved midrib with paired leaflets"""
    o = f'<path d="M{n(-6 * s)} {n(2 * s)}Q0 {n(-1.5 * s)} {n(6 * s)} {n(1.2 * s)}"/>'
    for i in range(1, 10):
        u = i / 10; x = -6 + 12 * u; y = 2 * (1 - u) ** 2 + -1.5 * 2 * u * (1 - u) + 1.2 * u * u
        L = 3.4 * math.sin(math.pi * (0.15 + 0.85 * u)) * s
        for sd in (1, -1):
            o += f'<path d="M{n(x * s)} {n(y * s)}q{n(L * 0.55)} {n(sd * L * 0.3)} {n(L * 0.95)} {n(sd * L * 0.85)}"/>'
    return o
MOTIF = {'holly': holly, 'berries': berries, 'star': star, 'flower': flower, 'coconut': coconut, 'frond': frond}

def vine_row(x0, x1, y0, phase):
    """a scrolling stem across the label: a wave with leaves along it, tendrils curling off it"""
    o = []; L = 44.0; A = 4.2
    ys = lambda x: y0 + A * math.sin(2 * math.pi * (x - x0) / L + phase)
    dys = lambda x: A * 2 * math.pi / L * math.cos(2 * math.pi * (x - x0) / L + phase)
    xs = [x0 + i * 0.8 for i in range(int((x1 - x0) / 0.8) + 1)]
    o.append(f'<path d="{P([(x, ys(x)) for x in xs], False)}" stroke-width="0.45"/>')
    i = 0; x = x0 + 3
    while x < x1:
        ang = math.degrees(math.atan(dys(x))); sd = 1 if i % 2 else -1
        o.append(f'<g transform="translate({n(x)} {n(ys(x))}) rotate({n(ang + sd * 52)})">{leaf(6.4 - (i % 3) * 0.6, 2.5)}</g>')
        if i % 4 == 1:                                     # a tendril curling away
            sp = [(0.32 * t_ * math.cos(t_ * 1.1), 0.32 * t_ * math.sin(t_ * 1.1)) for t_ in [k / 10 for k in range(0, 80)]]
            sp = [(5.2 - px, -sd * py) for px, py in reversed(sp)]
            o.append(f'<g transform="translate({n(x + 2.2)} {n(ys(x + 2.2))}) rotate({n(ang - sd * 30)})"><path d="{P(sp, False)}"/></g>')
        x += 4.6; i += 1
    return ''.join(o)

PLACES = [('flower', 0.9), ('holly', 1.0), ('coconut', 0.95), ('star', 0.7), ('frond', 0.95), ('holly', 0.85), ('flower', 0.8), ('star', 0.55)]
def pattern(x0, y0, x1, y1):
    o = []; row = 0; y = y0 + 6
    while y < y1 + 6:
        o.append(vine_row(x0 - 10, x1 + 10, y, row * math.pi))
        # between the waves: motifs at the troughs, berries and small stars in the gaps
        k = 0; x = x0 - 4 + (11 if row % 2 else 0)
        while x < x1 + 6:
            m, sc = PLACES[(k + row * 3) % len(PLACES)]
            rot = ((k * 37 + row * 23) % 60) - 30
            o.append(f'<g transform="translate({n(x)} {n(y + 9.5)}) rotate({rot})">{MOTIF[m](sc)}</g>')
            if m in ('holly', 'frond'):
                o.append(f'<g transform="translate({n(x + 4.5)} {n(y + 11.5)})">{berries(0.75)}</g>')
            o.append(f'<g transform="translate({n(x + 11)} {n(y + 6.0)})">{star(0.32)}</g>')
            x += 22; k += 1
        y += 19; row += 1
    return f'<g id="Pattern" fill="none" stroke="{TINT}" stroke-width="0.3" stroke-linejoin="round" stroke-linecap="round">{"".join(o)}</g>'

# ---------- panels ----------
def medallion(cx, cy, rx, ry, pad=0.0):
    """an arch-topped window: straight sides, a round top and bottom; returns its path"""
    k = 0.5523
    return (f'M{n(cx - rx)} {n(cy)}C{n(cx - rx)} {n(cy - ry * k)} {n(cx - rx * k)} {n(cy - ry)} {n(cx)} {n(cy - ry)}'
            f'C{n(cx + rx * k)} {n(cy - ry)} {n(cx + rx)} {n(cy - ry * k)} {n(cx + rx)} {n(cy)}'
            f'C{n(cx + rx)} {n(cy + ry * k)} {n(cx + rx * k)} {n(cy + ry)} {n(cx)} {n(cy + ry)}'
            f'C{n(cx - rx * k)} {n(cy + ry)} {n(cx - rx)} {n(cy + ry * k)} {n(cx - rx)} {n(cy)}Z')
def window(cx, cy, rx, ry):
    """the cream window knocked out of the pattern, with a double red rule and a ring of dots"""
    o = [f'<path d="{medallion(cx, cy, rx + 3.2, ry + 3.2)}" fill="{PAPER}"/>',
         f'<path d="{medallion(cx, cy, rx + 1.6, ry + 1.6)}" fill="none" stroke="{RED}" stroke-width="0.9"/>',
         f'<path d="{medallion(cx, cy, rx + 0.4, ry + 0.4)}" fill="none" stroke="{RED}" stroke-width="0.2"/>']
    for i in range(72):
        a = i / 72 * 2 * math.pi
        o.append(f'<circle cx="{n(cx + (rx + 2.75) * math.cos(a))}" cy="{n(cy + (ry + 2.75) * math.sin(a))}" r="0.22" fill="{RED}"/>')
    return ''.join(o)
def arc_text(s, cx, cy, r, size, font, fill, track, idn):
    """text on the upper arc of a circle (a live text-on-path)"""
    d = f'M{n(cx - r)} {n(cy)}A{n(r)} {n(r)} 0 0 1 {n(cx + r)} {n(cy)}'
    return (f'<path id="{idn}" d="{d}" fill="none"/><text font-family="{font}" font-size="{n(size)}" fill="{fill}" '
            f'letter-spacing="{n(track * size)}"><textPath href="#{idn}" startOffset="50%" text-anchor="middle">{html.escape(s)}</textPath></text>')
def rule_star(cx, y, half):
    return (f'<path d="M{n(cx - half)} {n(y)}H{n(cx - 3)}M{n(cx + 3)} {n(y)}H{n(cx + half)}" stroke="{RED}" stroke-width="0.25"/>'
            f'<g transform="translate({n(cx)} {n(y)})" fill="{RED}">{star(0.48)}</g>')

def front(cx):
    cy, rx, ry = 50.0, 31.0, 37.0; o = [window(cx, cy, rx, ry)]
    o.append(arc_text('The Vanilla Shop', cx, cy - 2, ry - 6.2, 3.6, 'FellSC', RED, 0.2, 'arcF'))
    o.append(leaf_mark(cx, 21.0, 7.2, RED))
    o.append(t('Wine', cx, 56.0, 23.0, 'Gloock', RED))
    o.append(rule_star(cx, 61.6, 17))
    o.append(t('Pure king coconut water', cx, 69.6, 4.7, 'FellIt', RED))
    o.append(f'<circle cx="{n(cx)}" cy="79.8" r="5.4" fill="{RED}"/><circle cx="{n(cx)}" cy="79.8" r="4.5" fill="none" stroke="{PAPER}" stroke-width="0.2"/>')
    o.append(t('100%', cx, 81.1, 3.5, 'Gloock', PAPER))
    return ''.join(o)

def back(cx):
    cy, rx, ry = 50.0, 30.0, 37.0; o = [window(cx, cy, rx, ry)]
    y = 25.6
    for l in ['Experience the purity of', 'king coconut water', 'enhanced with natural', 'spices, authentic vanilla', 'extract, and luscious fruits.']:
        o.append(t(l, cx, y, 3.75, 'Fell', RED)); y += 4.45
    y += 0.4; o.append(rule_star(cx, y, 15)); y += 4.9
    o.append(t('alcoholic vanilla extract', cx, y, 3.4, 'FellSC', RED, track=0.08)); y += 3.2
    o.append(rule_star(cx, y, 15)); y += 5.6
    for l in ['Naturally smooth,', 'refreshingly tropical,', 'and crafted to', 'elevate every sip.']:
        o.append(t(l, cx, y, 3.75, 'FellIt', RED)); y += 4.45
    o.append(t('750ml', cx, y + 2.4, 3.6, 'Gloock', RED, track=0.04))
    return ''.join(o)

def borders():
    o = []
    for y, w in ((2.4, 0.9), (3.6, 0.2), (H - 2.4, 0.9), (H - 3.6, 0.2)):
        o.append(f'<path d="M{-BLEED} {n(y)}H{n(W + BLEED)}" stroke="{RED}" stroke-width="{w}"/>')
    return ''.join(o)

def svg(fontdir=None, cut=True):
    css = ('<defs><style>' + ''.join(f"@font-face{{font-family:{k};src:url(file://{fontdir}/{v})}}" for k, v in FONTS.items())
           + '</style></defs>') if fontdir else ''
    b = BLEED
    body = pattern(-b, 4.5, W + b, H - 4.5) + borders() + front(FX) + back(BX)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{n(W + 2 * b)}mm" height="{n(H + 2 * b)}mm" viewBox="{n(-b)} {n(-b)} {n(W + 2 * b)} {n(H + 2 * b)}">'
            f'<title>King coconut wine, Christmas wraparound label, {W:g} x {H:g} mm, 3 mm bleed, one ink</title>{css}'
            f'<rect id="Paper" x="{n(-b)}" y="{n(-b)}" width="{n(W + 2 * b)}" height="{n(H + 2 * b)}" fill="{PAPER}"/>'
            f'<defs><clipPath id="band"><rect x="{n(-b)}" y="4.5" width="{n(W + 2 * b)}" height="{n(H - 9)}"/></clipPath></defs>'
            f'<g id="Label">{body.replace("<g id=\"Pattern\"", "<g id=\"Pattern\" clip-path=\"url(#band)\"", 1)}</g>'
            + (f'<rect id="Cut_line" width="{n(W)}" height="{n(H)}" fill="none" stroke="#EC008C" stroke-width="0.2"/>' if cut else '') + '</svg>')

if __name__ == '__main__':
    out, fontdir = sys.argv[1], sys.argv[2]; os.makedirs(out, exist_ok=True)
    open(f'{out}/xmas.svg', 'w', encoding='utf-8').write(svg(fontdir)); print('ok')
