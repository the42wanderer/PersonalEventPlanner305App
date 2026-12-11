import cv2, numpy as np, sys
from PIL import Image
def sticker(src, dst, r=12, pad=30):
    a=np.array(Image.open(src).convert('RGBA')); a=np.pad(a,((pad,pad),(pad,pad),(0,0)))
    k=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1))
    d=cv2.GaussianBlur(cv2.dilate((a[...,3]>20).astype(np.uint8)*255,k),(3,3),0)
    base=np.zeros_like(a); base[...,:3]=255; base[...,3]=d
    out=Image.alpha_composite(Image.fromarray(base),Image.fromarray(a)); out.crop(out.getbbox()).save(dst)
P=sys.argv[1]
items={'vanilla-iced-latte':'items/vanilla-iced-latte.png','caramel-iced-latte':'items/caramel-iced-latte.png','vanilla-iced-mocha':'items/vanilla-iced-mocha.png',
 'classic-mojito':'vec/classic-mojito.png','strawberry-mojito':'vec/strawberry-mojito.png','kiwi-mojito':'vec/kiwi-mojito.png',
 'chicken-sandwich':'vec/chicken-sandwich.png','soya-sandwich':'vec/soya-sandwich.png','egg-sandwich':'vec/egg-sandwich.png',
 'brownies':'vec/brownies.png','tote-bag':'vec/tote-bag.png'}
for k,v in items.items(): sticker(f'{P}/{v}',f'{P}/final/{k}.png', r=10 if v.startswith('items') else 14)
ims=[Image.open(f'{P}/final/{k}.png') for k in list(items)[6:]]
sh=Image.new('RGBA',(1500,560),(245,232,205,255))
for i,im in enumerate(ims): im.thumbnail((290,520)); sh.paste(im,(i*300,10),im)
sh.save(f'{P}/check_items2.png')
