# A 750 ml Bordeaux bottle in green glass, seen straight on, with a label wrapped round it (mapped onto the cylinder,
# so it narrows and darkens towards the sides as a real label does). For judging the label on the bottle.
#   bottle(label_png, label_w_mm, label_h_mm, bottom_mm) -> PIL image
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
K = 5                                  # px per mm
H, D, NECK = 300.0, 75.0, 29.5         # bottle height, body diameter, neck diameter (mm)
BODY, SHOULDER = 192.0, 38.0           # body height from the base, shoulder rise
def profile(y):
    """half-width (mm) at height y above the base"""
    if y < BODY: return D / 2 - (2.0 if y < 3 else 0) * (1 - y / 3) if y < 3 else D / 2
    if y < BODY + SHOULDER:
        u = (y - BODY) / SHOULDER; s = 0.5 - 0.5 * np.cos(np.pi * u)
        return D / 2 + (NECK / 2 - D / 2) * s
    if y > H - 6: return NECK / 2 + 1.2                                      # the lip under the capsule
    return NECK / 2
def bottle(label_png, lw, lh, bottom, glass=(32, 62, 30), face=None):
    """face: the point along the label (mm) that faces the viewer; a wraparound continues past its ends with the gap"""
    face = lw / 2 if face is None else face; circ = np.pi * D
    Wp, Hp = int((D + 40) * K), int((H + 30) * K); cx = Wp / 2; base = Hp - 15 * K
    img = np.zeros((Hp, Wp, 3), np.float32) + np.array([236, 230, 220], np.float32)
    lab = np.asarray(Image.open(label_png).convert('RGBA')).astype(np.float32); lk = lab.shape[1] / lw
    mask = np.zeros((Hp, Wp), np.float32)
    for py in range(Hp):
        y = (base - py) / K
        if y < 0 or y > H: continue
        r = profile(y); x = (np.arange(Wp) - cx) / K
        inside = np.abs(x) < r
        if not inside.any(): continue
        th = np.arcsin(np.clip(x / max(r, 1e-6), -1, 1))
        shade = 0.38 + 0.62 * np.cos(th) ** 1.6
        col = np.array(glass, np.float32)[None, :] * shade[:, None]
        hi = np.exp(-((th + 0.72) / 0.07) ** 2) * 120 + np.exp(-((th - 0.95) / 0.05) ** 2) * 40
        col += hi[:, None]
        if y > H - 34:                                                        # the capsule: matte black
            col = np.array([28, 25, 23], np.float32)[None, :] * (0.55 + 0.45 * np.cos(th))[:, None] + hi[:, None] * 0.35
        # the label on the body
        if bottom <= y <= bottom + lh and y < BODY:
            u = (face + th * r) % circ; ok = inside & (u >= 0) & (u <= lw)
            v = (bottom + lh - y) * lk
            src = lab[int(np.clip(v, 0, lab.shape[0] - 1)), np.clip((u * lk).astype(int), 0, lab.shape[1] - 1)]
            lsh = (0.70 + 0.30 * np.cos(th)) [:, None]
            a = (src[:, 3:4] / 255) * ok[:, None]                          # the die's clipped corners show the glass
            lab_col = src[:, :3] * lsh + np.exp(-((th + 0.72) / 0.09) ** 2)[:, None] * 22
            col = col * (1 - a) + lab_col * a
        img[py] = np.where(inside[:, None], col, img[py]); mask[py] = inside
    im = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8))
    sh = Image.new('L', im.size, 0); ImageDraw.Draw(sh).ellipse((cx - D * K * 0.62, base - 3 * K, cx + D * K * 0.62, base + 5 * K), fill=120)
    sh = sh.filter(ImageFilter.GaussianBlur(10))
    bg = Image.new('RGB', im.size, (236, 230, 220)); bg.paste((150, 140, 128), (0, 0), sh)
    bg.paste(im, (0, 0), Image.fromarray((mask * 255).astype(np.uint8)))
    return bg

def trim(png, w, h, bleed, corner, out):
    """the label as cut: bleed removed, the die's concave corners made transparent"""
    im = Image.open(png).convert('RGBA'); k = im.width / (w + 2 * bleed); b = round(bleed * k)
    im = im.crop((b, b, im.width - b, im.height - b)); m = Image.new('L', im.size, 255); d = ImageDraw.Draw(m); r = corner * k
    for x, y in ((0, 0), (im.width, 0), (0, im.height), (im.width, im.height)): d.ellipse((x - r, y - r, x + r, y + r), fill=0)
    im.putalpha(m); im.save(out); return out
