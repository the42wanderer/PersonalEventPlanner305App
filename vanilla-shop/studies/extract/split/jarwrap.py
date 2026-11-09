# 100 g jar wraps, No. 04 Vanilla Paste and No. 05 Vanilla Powder, on the printer's template: 200 x 42 mm, 3 mm bleed.
# The extract labels' Split design (splitwrap.py) at print size (no scaling): the colour half with the painted
# flower, the brand line, the story and the facts; the cream half with the front card (English and Sinhala names,
# the net weight) and, to its right, the name in Tamil, ingredients, price, barcode, dates and maker.
# Nothing here comes from a label on sale: anything still to confirm is boxed (PLACE) and listed in TO_FILL.
#   python3 jarwrap.py ARTDIR OUTDIR
import sys, os
sys.path.insert(0, '/tmp/claude-0/-home-user-PersonalEventPlanner305App/0712b206-ea71-562e-9a83-45f8f096455f/scratchpad/ext/w')
from kit import width, logo, txt, caps, rule, para, ean13
from content import MAKER
W, H, CX, B = 200, 42, 100, 3.0
PAPER = '#F7EFDC'
# 3 mm letter height for the names (Noto Serif Sinhala Bold 0.59 em, Tamil Bold 0.57 em), printed at this size
SI, TA = round(3 / 0.59, 2), round(3 / 0.57, 2)
# Powder in Sinhala: පිටි (as in කිරි පිටි, milk powder), not කුඩු, which is slang for heroin.
SHORT = 'Grown in the hills of Kandy, Matale and Nuwara Eliya, where every vanilla flower is pollinated by hand.'
JAR = {
    '04': dict(no='No. 04', l1='Vanilla', l2='Paste', kind='NATURAL VANILLA PASTE', si='වැනිලා පේස්ට්', ta='வெனிலா பேஸ்ட்',
               tail=' Made from the cured pods, seeds and all, for baking and desserts.', texture='seeds',
               look=dict(dark='#4D2913', deep='#9A5126', on='#FCF4EE', on2='#DDBDAA')),
    '05': dict(no='No. 05', l1='Vanilla', l2='Powder', kind='NATURAL VANILLA POWDER', si='වැනිලා පිටි', ta='வெனிலா தூள்',
               tail=' Made from the cured pods, dried and ground, for drinks and baking.', texture='dust', no_at=(8.2,),
               look=dict(dark='#3F2A1E', deep='#7A5C46', on='#3F2A1E', on2='#7A5C46')),
}
# Mandatory text at the regulations' sizes (research/label-text-rules.md): ingredients and the maker's name and
# address with letters 1.5 mm high (Geist x-height 0.53 em -> 2.85 mm type); the dates bold with figures 1.5 mm
# (Geist Bold caps 0.71 em -> 2.2 mm type); the names 3 mm (above).
LEGAL, DATE = 2.85, 2.2
MAKER2 = ['Agroventuresexports (Pvt) Ltd', 'Level 26, East Tower, World Trade Center,', 'Echelon Square, Colombo, Sri Lanka.']
WEB = 'www.agroventuresexports.com  ·  +94 11 287 8766'
PH_EAN = '2000000000008'            # in-store number range, never a real product: an obvious placeholder
MASTER = False                     # True: placeholder boxes drawn (they become the TO_FILL layer)
def place(x, y, w, h):
    return f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" fill="#FF2BA6" opacity="0.3" rx="0.4"/>' if MASTER else ''
DATE3 = (('MRP Rs.', 'උ.සි.මි.රු.', 'விலைரூபா'), ('MFD', 'නි.දි.', 'பொ.செ திகதி'), ('EXP', 'කා.ඉ.දි.', 'மு.திகதி'))   # as on the tea pack on sale

def texture(im, kind, look):
    """what the jar holds, as a texture over the painting: 'seeds' - a fine scatter of vanilla seeds (the paste);
    'dust' - a fine matte dusting (the powder)"""
    import numpy as np
    from PIL import Image, ImageDraw, ImageFilter
    if not kind: return im
    rng = np.random.default_rng(7); w, h = im.size; ov = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    if kind == 'seeds':
        for _ in range(int(w * h / 400 * 0.09)):                               # about 9 seeds per cm²
            x, y = rng.uniform(0, w), rng.uniform(0, h); r = rng.uniform(1.1, 2.0); e = rng.uniform(1.6, 2.6); t = rng.uniform(0, np.pi)
            pts = [(x + r * e * np.cos(a) * np.cos(t) - r * np.sin(a) * np.sin(t), y + r * e * np.cos(a) * np.sin(t) + r * np.sin(a) * np.cos(t))
                   for a in np.linspace(0, 2 * np.pi, 10)]
            d.polygon(pts, fill=(20, 11, 6, int(rng.uniform(110, 190))))
        ov = ov.filter(ImageFilter.GaussianBlur(0.5))
    else:
        c = tuple(int(look['dark'][i:i + 2], 16) for i in (1, 3, 5))
        for _ in range(int(w * h / 400 * 1.6)):
            x, y = rng.uniform(0, w), rng.uniform(0, h); r = rng.uniform(0.5, 1.3)
            d.ellipse((x - r, y - r, x + r, y + r), fill=c + (int(rng.uniform(25, 60)),))
        ov = ov.filter(ImageFilter.GaussianBlur(0.6))
    return Image.alpha_composite(im.convert('RGBA'), ov).convert('RGB')

def art(k, artdir):
    """the painting (jarart.py, 172 x 70 mm) scaled to the label height; its right 103 mm are the colour half and its
    left bleed; the top and bottom bleed repeat the edge rows"""
    import numpy as np
    from PIL import Image
    im = Image.open(f'{artdir}/wart-{k}.png').convert('RGB'); s = H / 70
    im = im.resize((round(im.width * s), round(H * 20)), Image.LANCZOS)
    full = round((CX + B) * 20); im = im.crop((im.width - full, 0, im.width, im.height))
    im = texture(im, JAR[k].get('texture'), JAR[k]['look'])
    a = np.pad(np.asarray(im), ((round(B * 20),) * 2, (0, 0), (0, 0)), mode='reflect')
    p = f'{artdir}/jart-{k}.jpg'; Image.fromarray(a).save(p, quality=94); return p

def wrap(k, artdir):
    j = JAR[k]; L = j['look']; c, d, on, on2 = L['dark'], L['deep'], L['on'], L['on2']
    o = [f'<rect x="{-B}" y="{-B}" width="{W + 2 * B}" height="{H + 2 * B}" fill="{PAPER}"/>',
         f'<image href="file://{art(k, artdir)}" x="{-B}" y="{-B}" width="{CX + B}" height="{H + 2 * B}" preserveAspectRatio="none"/>']
    # ---- colour half: brand line, story, the species and origin, ingredients, number
    x0, x1 = 5.5, 50
    o.append(txt('Savor the calm.', x0, 7.6, 3.6, on, 'IS'))
    p, ye = para(SHORT + j['tail'], x0, 12.0, 56 - x0, 1.75, 2.35, on); o += p             # the story runs a little wider
    o.append(place(x0 - 0.4, ye - 1.7, 56 - x0 + 0.8, 2.3))                 # the closing line: copy to confirm
    y = 19.6
    o += [rule(x0, y, x1, y, on, 0.18, 0.5), caps('SPECIES', x0, y + 2.5, 1.1, on2, tr=0.22), txt('Vanilla planifolia', x0, y + 5.0, 1.75, on),
          caps('ORIGIN', x0 + (x1 - x0) * 0.57, y + 2.5, 1.1, on2, tr=0.22), txt('Sri Lanka', x0 + (x1 - x0) * 0.57, y + 5.0, 1.75, on),
          rule(x0, y + 6.6, x1, y + 6.6, on, 0.18, 0.5)]
    o.append(caps('INGREDIENTS', x0, 29.4, 1.1, on2, tr=0.22))
    ing = 'To be supplied by production.'
    p, ye = para(ing, x0, 33.0, x1 - x0, LEGAL, 3.3, on); o += p
    o.append(place(x0 - 0.4, 30.8, x1 - x0 + 0.8, ye - 30.8 + 1.2))
    o.append(txt(j['no'], CX - 3.5, *j.get('no_at', (38.8,)), 4.4, on, 'IS', 'end'))
    # ---- front card: logo, the English name, the Sinhala name, what it is, the net weight
    cx0, cx1 = CX + 3, CX + 41; mx = (cx0 + cx1) / 2; a = 2.2
    for bx, by, dx, dy in ((cx0, 3.2, 1, 1), (cx1, 3.2, -1, 1), (cx0, 38.8, 1, -1), (cx1, 38.8, -1, -1)):
        o.append(f'<path d="M{bx:.2f} {by + dy * a:.2f}V{by:.2f}H{bx + dx * a:.2f}" fill="none" stroke="{c}" stroke-width="0.24"/>')
    o += [logo(mx, 7.0, 5.2, c), txt(j['l1'], mx, 15.6, 7.4, c, 'IS', 'middle'), txt(j['l2'], mx, 21.6, 7.4, c, 'IS', 'middle'),
          txt(j['si'], mx, 27.7, SI, c, 'SiB', 'middle'), caps(j['kind'], mx, 31.7, 1.15, d, 'middle', 0.22),
          txt('100 g', mx, 38.0, 4.2, c, 'IS', 'middle')]
    # ---- right of the card: the name in Tamil; barcode with price and dates; the maker
    rx0, rx1 = CX + 43.5, W - 3
    o.append(txt(j['ta'], rx0, 7.6, TA, d, 'TaB'))                         # the name in Tamil, in the second ink
    o.append(rule(rx0, 10.6, rx1, 10.6, c, 0.15, 0.4))
    b, bw = ean13(PH_EAN, rx0 + 1.2, 12.8, 0.22, 5.2, '#1A120C'); o += b
    o += [place(rx0 - 0.2, 11.8, bw + 3.2, 9.0), caps('PLACEHOLDER · REPLACE', rx0, 23.4, 0.9, '#C0007A', tr=0.12)]
    bx = rx0 + bw + 4.6
    for i, ((en, si, ta), v) in enumerate(zip(DATE3, ('____', '__/__/____', '__/__/____'))):
        yy = 12.9 + i * 4.75
        o += [caps(en, bx, yy, 0.95, d, tr=0.2), txt(v, bx + width(en, 'RW', 0.95, 0.2) + 1.6 if i == 0 else bx + 6.2, yy, DATE, c, 'GB'),
              txt(si, bx, yy + 2.3, 2.0, d, 'SiS'), txt(ta, bx + width(si, 'SiS', 2.0) + 1.2, yy + 2.3, 1.8, d, 'TaS')]
    o.append(place(bx - 0.4, 10.9, rx1 - bx + 0.6, 14.3))
    y = 27.0
    o += [caps('MANUFACTURED & MARKETED BY', rx0, y, 0.95, d, tr=0.2), caps('PRODUCT OF SRI LANKA', rx1, y, 0.95, d, 'end', 0.2)]
    for i, l in enumerate(MAKER2): o.append(txt(l, rx0, y + 3.3 + i * 3.25, LEGAL, c, 'G'))   # regular: legal size without shouting
    o.append(txt(WEB, rx0, y + 3.3 + 3 * 3.25 - 0.6, 1.7, c))
    return o

def svg(o, w=W, h=H):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w + 2 * B}mm" height="{h + 2 * B}mm" viewBox="{-B} {-B} {w + 2 * B} {h + 2 * B}">'
            + ''.join(o) + '</svg>')
if __name__ == '__main__':
    artdir, out = sys.argv[1], sys.argv[2]; os.makedirs(out, exist_ok=True)
    for k in JAR:
        open(f'{out}/jar-{k}.svg', 'w', encoding='utf-8').write(svg(wrap(k, artdir)))
    print('ok')
