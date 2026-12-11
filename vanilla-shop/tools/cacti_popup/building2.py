"""Stylised vector of the venue photo: photocopy base + clean glass facade + redrawn banners."""
import sys, re, cv2, numpy as np
sys.path.insert(0, sys.path[0])
from trace import mask_path
SRC, LOGO, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
W, H = 1600, 1200
INK, PAPER, RED, YEL, CREAM = '#151312', '#E8E3D9', '#B3202E', '#F2CB2E', '#F4EFE6'
G_MID, G_DARK, G_LIGHT, G_LINE = '#3E9C86', '#1D5C4E', '#86CDB8', '#0E2C25'
im = cv2.resize(cv2.imread(SRC), (W, H), interpolation=cv2.INTER_AREA)
FACADE = np.float32([(538,597), (1199,459), (1203,920), (516,941)])
BAN = {
 'na':   [(608,660), (712,650), (710,814), (610,822)],
 'cacti':[(725,652), (912,622), (916,716), (725,736)],
 'sale': [(723,740), (915,718), (915,793), (723,812)],
 'vs':   [(934,615), (1020,603), (1028,773), (940,779)],
}
fmask = np.zeros((H, W), np.uint8); cv2.fillPoly(fmask, [FACADE.astype(np.int32)], 1)
bmask = np.zeros((H, W), np.uint8)
for q in BAN.values(): cv2.fillPoly(bmask, [np.int32(q)], 1)

# ---- photocopy base (everything) -----------------------------------------
g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY)
g = cv2.createCLAHE(clipLimit=2.2, tileGridSize=(8, 8)).apply(g)
g = cv2.bilateralFilter(g, 9, 45, 9)
g = cv2.GaussianBlur(g, (3, 3), 0)
levels = [(0, 62, INK), (62, 120, '#5E5952'), (120, 175, '#A39D93'), (175, 256, PAPER)]
lbl = np.zeros_like(g)
for i, (a, b, _) in enumerate(levels): lbl[(g >= a) & (g < b)] = i
for _ in range(2):
    v = np.stack([cv2.blur((lbl == i).astype(np.float32), (5, 5)) for i in range(4)]); lbl = v.argmax(0).astype(np.uint8)
base = [f'<rect width="{W}" height="{H}" fill="{PAPER}"/>']
# stacked: draw each darker level as union of itself and darker levels -> no seams
for i in (2, 1, 0):
    m = (lbl <= i)
    base.append(f'<path fill="{levels[i][2]}" fill-rule="evenodd" d="{mask_path(m, 1.3, 0.9, 25)}"/>')

# ---- facade -------------------------------------------------------------
fac = [f'<path fill="{G_MID}" d="M{"L".join(f"{x},{y}" for x,y in FACADE)}Z"/>']
lum = cv2.cvtColor(im, cv2.COLOR_BGR2LAB)[:, :, 0]
lum = cv2.bilateralFilter(lum, 9, 40, 9)
inside = fmask.astype(bool)
dark = (lum < 95) & inside
light = (lum > 168) & inside
for m, c in ((dark, G_DARK), (light, G_LIGHT)):
    m = cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)).astype(bool)
    fac.append(f'<path fill="{c}" fill-rule="evenodd" d="{mask_path(m, 1.4, 1.0, 40)}"/>')
# projective grid
Hm = cv2.getPerspectiveTransform(np.float32([(0,0),(1,0),(1,1),(0,1)]), FACADE)
def pp(u, v):
    p = Hm @ [u, v, 1]; return p[0]/p[2], p[1]/p[2]
COLS, ROWS = 13, 4
grid = []
for i in range(1, COLS):
    (x1,y1),(x2,y2) = pp(i/COLS,0), pp(i/COLS,1); grid.append(f'M{x1:.1f},{y1:.1f}L{x2:.1f},{y2:.1f}')
for j in range(1, ROWS):
    for vv in (j/ROWS, j/ROWS+0.035):
        (x1,y1),(x2,y2) = pp(0,vv), pp(1,vv); grid.append(f'M{x1:.1f},{y1:.1f}L{x2:.1f},{y2:.1f}')
fac.append(f'<path fill="none" stroke="{G_LINE}" stroke-width="2.2" d="{"".join(grid)}"/>')
# y2k shine streaks clipped to facade
fac.append('<g clip-path="url(#facclip)" opacity=".55">' + ''.join(
    f'<path fill="#E8FFF7" d="M{x},{1000}L{x+w},{1000}L{x+w+420},{400}L{x+420},{400}Z"/>' for x, w in ((380, 26), (420, 9), (640, 40), (700, 12))) + '</g>')
fac.append(f'<path fill="none" stroke="{INK}" stroke-width="5" stroke-linejoin="round" d="M{"L".join(f"{x},{y}" for x,y in FACADE)}Z"/>')

# ---- banners (clean redraws, affine from local box) -----------------------
logo = open(LOGO).read()
lw, lh = map(float, re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', logo).groups())
logo_d = re.search(r' d="([^"]+)"', logo).group(1)
def aff(q, w, h):
    (x0,y0),(x1,y1),_,(x3,y3) = q
    return f'matrix({(x1-x0)/w:.5f},{(y1-y0)/w:.5f},{(x3-x0)/h:.5f},{(y3-y0)/h:.5f},{x0},{y0})'
F = "font-family=\"'Archivo Black',sans-serif\""
def person(x, top, shirt, pants):
    foot = 172
    return (f'<rect x="{x-11}" y="{top+42}" width="9" height="{foot-top-42}" rx="3" fill="{pants}"/>'
            f'<rect x="{x+2}" y="{top+42}" width="9" height="{foot-top-42}" rx="3" fill="{pants}"/>'
            f'<path d="M{x-15},{top+64} L{x-15},{top+26} Q{x-15},{top+18} {x-7},{top+18} L{x+7},{top+18} Q{x+15},{top+18} {x+15},{top+26} L{x+15},{top+64}Z" fill="{shirt}" stroke="{INK}" stroke-width=".8"/>'
            f'<circle cx="{x}" cy="{top+9}" r="8.5" fill="#8A6A55"/>')
ban = []
w, h = 130, 200
ban.append(f'<g transform="{aff(BAN["na"], w, h)}"><rect width="{w}" height="{h}" fill="{CREAM}"/>'
  f'<rect width="{w}" height="26" fill="{RED}"/><text x="{w/2}" y="18" fill="{CREAM}" font-size="13" text-anchor="middle" {F}>NEW ARRIVALS</text>'
  + person(34, 36, '#E9E4DC', '#3A3633') + person(65, 44, '#4B403A', '#2A2624') + person(96, 34, '#F2EEE8', '#3A3633') +
  f'<rect y="{h-26}" width="{w}" height="26" fill="{YEL}"/><text x="{w-6}" y="{h-8}" fill="{CREAM}" stroke="{INK}" stroke-width=".6" font-size="12" text-anchor="end" {F}>FITS ON SALE</text></g>')
w, h = 240, 105
s = 200/lw
ban.append(f'<g transform="{aff(BAN["cacti"], w, h)}"><rect width="{w}" height="{h}" fill="{CREAM}"/>'
  f'<path fill="{RED}" fill-rule="evenodd" transform="translate({(w-lw*s)/2:.1f},{(h-lh*s)/2:.1f}) scale({s:.4f})" d="{logo_d}"/></g>')
w, h = 240, 92
star = ' '.join(f'{150+ (42 if i%2==0 else 30)*np.cos(i*np.pi/12):.1f},{62+(30 if i%2==0 else 20)*np.sin(i*np.pi/12):.1f}' for i in range(24))
ban.append(f'<g transform="{aff(BAN["sale"], w, h)}"><rect width="{w}" height="{h}" fill="{RED}"/>'
  f'<rect x="6" y="6" width="104" height="{h-12}" fill="{CREAM}"/>'
  f'<text x="12" y="30" fill="{RED}" font-size="12" {F}>EXCLUSIVE</text><text x="12" y="44" fill="{RED}" font-size="12" {F}>IN-STORE</text><text x="12" y="58" fill="{RED}" font-size="12" {F}>OFFERS</text>'
  f'<polygon points="{star}" fill="{CREAM}"/>'
  f'<text x="172" y="38" fill="{CREAM}" font-size="27" text-anchor="middle" {F}>POP-UP</text>'
  f'<text x="160" y="76" fill="{YEL}" stroke="{RED}" stroke-width="1" font-size="27" text-anchor="middle" {F}>SALE</text></g>')
w, h = 100, 200
cup = lambda x, c: f'<path d="M{x},96 L{x+20},96 L{x+17},140 L{x+3},140Z" fill="{c}" stroke="{INK}" stroke-width="1.2"/><path d="M{x+14},96 L{x+20},80" stroke="{INK}" stroke-width="2"/>'
ban.append(f'<g transform="{aff(BAN["vs"], w, h)}"><rect width="{w}" height="{h}" fill="{RED}"/>'
  f'<text x="8" y="22" fill="{YEL}" font-size="11" {F}>THE</text><text x="8" y="38" fill="{YEL}" font-size="15" {F}>VANILLA</text><text x="8" y="56" fill="{YEL}" font-size="17" {F}>SHOP</text>'
  f'<rect x="0" y="70" width="{w}" height="104" fill="{CREAM}"/>' + cup(14,'#C4303C') + cup(40,'#6A3F9E') + cup(66,'#E07A2B') +
  f'<rect x="6" y="146" width="56" height="24" fill="{CREAM}" stroke="{RED}" stroke-width="1.5"/><text x="10" y="157" fill="{RED}" font-size="7" {F}>FRESH DAILY</text><text x="10" y="167" fill="{YEL}" stroke="{RED}" stroke-width=".4" font-size="9" {F}>TREATS</text>'
  f'<rect y="{h-26}" width="{w}" height="26" fill="{YEL}"/><text x="{w/2}" y="{h-9}" fill="{RED}" font-size="11.5" text-anchor="middle" {F}>REAL VANILLA</text></g>')
ban.append(f'<g transform="translate(686,1012) skewY(-2)"><rect x="-6" y="-28" width="52" height="34" fill="{PAPER}" stroke="{INK}" stroke-width="2"/><text x="0" y="0" fill="{INK}" font-size="30" {F}>48</text></g>')
ban += [f'<path fill="none" stroke="{INK}" stroke-width="2.5" stroke-linejoin="round" d="M{"L".join(f"{x},{y}" for x,y in q)}Z"/>' for q in BAN.values()]

svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">'
       f'<defs><clipPath id="facclip"><path d="M{"L".join(f"{x},{y}" for x,y in FACADE)}Z"/></clipPath></defs>'
       '<g id="base">' + ''.join(base) + '</g><g id="facade">' + ''.join(fac) + '</g><g id="banners">' + ''.join(ban) + '</g></svg>')
open(OUT, 'w').write(svg)
print(len(svg))
