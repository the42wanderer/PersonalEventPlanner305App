"""Comic-style vectors: brownies, 3 sandwiches, tote bag, mojito garnishes."""
import sys, re, math, os
P = sys.argv[1]; LOGO = sys.argv[2]
OL = '#1B1A22'; SW = 7
logo_d = re.search(r' d="([^"]+)"', open(LOGO).read()).group(1)
def poly(pts, fill, sw=SW, extra=''):
    return f'<path d="M{"L".join(f"{x:.1f},{y:.1f}" for x,y in pts)}Z" fill="{fill}" stroke="{OL}" stroke-width="{sw}" stroke-linejoin="round" {extra}/>'
def rpoly(pts, r, fill, sw=SW, extra=''):
    n=len(pts); d=''
    for i in range(n):
        p0,p1,p2=pts[i-1],pts[i],pts[(i+1)%n]
        def towards(a,b,t):
            L=math.dist(a,b); k=min(t,L/2)/L; return (a[0]+(b[0]-a[0])*k, a[1]+(b[1]-a[1])*k)
        a=towards(p1,p0,r); b=towards(p1,p2,r)
        d += (f'M{a[0]:.1f},{a[1]:.1f}' if i==0 else f'L{a[0]:.1f},{a[1]:.1f}') + f'Q{p1[0]:.1f},{p1[1]:.1f} {b[0]:.1f},{b[1]:.1f}'
    return f'<path d="{d}Z" fill="{fill}" stroke="{OL}" stroke-width="{sw}" stroke-linejoin="round" {extra}/>'
def svg(w,h,body,vb=None): return f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="{vb or f"0 0 {w} {h}"}" width="{w}" height="{h}">{body}</svg>'
def hl(d, w=6): return f'<path d="{d}" fill="none" stroke="#fff" stroke-width="{w}" stroke-linecap="round" opacity=".9"/>'
def logo(x,y,w,col='#1B1A2E'):
    s=w/933; return f'<path fill="{col}" fill-rule="evenodd" transform="translate({x},{y}) scale({s:.4f})" d="{logo_d}"/>'

# ---------------- brownies ----------------
def brownie(x,y,w,h,dx,dy):
    top=[(x,y),(x+w,y),(x+w+dx,y-dy),(x+dx,y-dy)]
    front=[(x,y),(x+w,y),(x+w,y+h),(x,y+h)]
    side=[(x+w,y),(x+w+dx,y-dy),(x+w+dx,y-dy+h),(x+w,y+h)]
    g=poly(front,'#3F2016')+poly(side,'#2C150D')+rpoly(top,10,'#6E3D27')
    # crackle top
    cx,cy=x+(w+dx)/2,y-dy/2
    g+=f'<path d="M{x+30},{y-14} q{w*0.2},{-dy*0.5} {w*0.45},{-dy*0.25} t{w*0.4},{-dy*0.35}" fill="none" stroke="#8E5538" stroke-width="10" stroke-linecap="round"/>'
    g+=f'<path d="M{x+w*0.35},{y-dy*0.82} l{w*0.12},{dy*0.3} l{w*0.18},{-dy*0.08}" fill="none" stroke="#2C150D" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>'
    g+=hl(f'M{x+dx+24},{y-dy+16} l{w*0.22},0',7)
    for i,(fx,fy) in enumerate([(.2,.35),(.55,.25),(.78,.6),(.35,.7),(.12,.8),(.65,.85)]):
        g+=f'<circle cx="{x+fx*w:.1f}" cy="{y+fy*h:.1f}" r="{7 if i%2 else 5}" fill="#22100A"/>'
    g+=f'<path d="M{x+8},{y+h*0.45} q{w*0.25},10 {w*0.5},0 t{w*0.48},4" fill="none" stroke="#5A2E1E" stroke-width="5" stroke-linecap="round"/>'
    return g
b = '<ellipse cx="400" cy="520" rx="360" ry="58" fill="#E9E6E1" stroke="#1B1A22" stroke-width="7"/><ellipse cx="400" cy="510" rx="300" ry="38" fill="#F7F5F2"/>'
b += brownie(120,330,230,150,90,70) + brownie(420,345,230,150,90,70) + brownie(270,200,230,150,90,70)
# vanilla pods
b += '<path d="M180,520 C320,560 520,548 690,500" fill="none" stroke="#1B1A22" stroke-width="22" stroke-linecap="round"/><path d="M180,520 C320,560 520,548 690,500" fill="none" stroke="#2A1E2A" stroke-width="10" stroke-linecap="round"/>'
b += '<path d="M200,505 C330,540 520,530 680,486" fill="none" stroke="#1B1A22" stroke-width="20" stroke-linecap="round"/><path d="M200,505 C330,540 520,530 680,486" fill="none" stroke="#3A2A35" stroke-width="8" stroke-linecap="round"/>'
open(f'{P}/vec/brownies.svg','w').write(svg(820,600,b))

# ---------------- sandwiches ----------------
def wedge(fill_kind, tx, ty, sc, rot):
    A,B,C=(110,500),(560,500),(335,95)
    g=''
    back=[(a+40,b2-28) for a,b2 in (A,B,C)]
    g+=rpoly(back,40,'#C9873F')
    # filling layer between slices
    fc={'chicken':('#F6F0DC','#E5DABA'),'soya':('#7B4A2B','#5E3620'),'egg':('#F8C630','#E9A91A')}[fill_kind]
    mid=[(a+20,b2-14) for a,b2 in (A,B,C)]
    # lettuce frill (scallops) around the mid triangle
    import math as m
    def scallops(pts, r, col, n=9, off=0):
        out=''
        for i in range(3):
            p,q=pts[i],pts[(i+1)%3]
            for k in range(n):
                t=(k+.5)/n; x=p[0]+(q[0]-p[0])*t; y=p[1]+(q[1]-p[1])*t
                out+=f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{col}" stroke="{OL}" stroke-width="6"/>'
        return out
    g+=scallops([(a+26,b2-6) for a,b2 in (A,B,C)], 30, '#6DBE45', 8)
    if fill_kind=='soya':
        g+=scallops([(a+12,b2-4) for a,b2 in (A,B,C)], 22, '#E2412F', 6)
    g+=scallops(mid, 26, fc[0], 9)
    if fill_kind=='egg':
        for (x,y) in [(140,470),(560,470),(330,150)]:
            g+=f'<circle cx="{x}" cy="{y}" r="34" fill="#FFFFFF" stroke="{OL}" stroke-width="6"/><circle cx="{x}" cy="{y}" r="16" fill="#F5A623" stroke="{OL}" stroke-width="4"/>'
        # cheese drip
        g+=f'<path d="M230,500 L470,500 L455,560 Q440,590 425,555 L410,520 L330,520 L318,575 Q305,600 292,570 L280,520 Z" fill="#F8C630" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>'
    if fill_kind=='chicken':
        for (x,y) in [(160,470),(520,478),(300,140),(430,300)]:
            g+=f'<path d="M{x-24},{y} q8,-26 28,-20 q22,-2 20,20 q-6,20 -26,18 q-20,2 -22,-18z" fill="#F1E3C4" stroke="{OL}" stroke-width="5"/>'
        g+=''.join(f'<circle cx="{x}" cy="{y}" r="3" fill="#3A3330"/>' for x,y in [(150,462),(166,476),(512,470),(296,134),(430,294)])
    if fill_kind=='soya':
        for (x,y) in [(150,478),(200,488),(500,480),(545,470),(320,140),(352,150)]:
            g+=f'<path d="M{x-16},{y} l8,-14 l16,-2 l10,12 l-6,14 l-18,2z" fill="#6A3B22" stroke="{OL}" stroke-width="4" stroke-linejoin="round"/>'
    # front slice: crust then face
    g+=rpoly([A,B,C],40,'#D8994A')
    inner=[(A[0]+40,A[1]-22),(B[0]-40,B[1]-22),(C[0],C[1]+48)]
    g+=rpoly(inner,26,'#F8E4B0',0)
    g+=hl(f'M{inner[2][0]-30},{inner[2][1]+70} L{inner[0][0]+70},{inner[0][1]-60}',8)
    g+=''.join(f'<circle cx="{x}" cy="{y}" r="4" fill="#E7C784"/>' for x,y in [(300,330),(360,380),(330,430),(270,420),(400,440),(340,280)])
    return f'<g transform="translate({tx},{ty}) rotate({rot},335,300) scale({sc})">{g}</g>'
for kind in ('chicken','soya','egg'):
    body = wedge(kind, 230, 20, 0.82, 10) + wedge(kind, 20, 120, 0.95, -6)
    open(f'{P}/vec/{kind}-sandwich.svg','w').write(svg(820,660,body))

# ---------------- tote bag ----------------
t = ''
for x in (205, 395):
    t += f'<path d="M{x},300 C{x-10},90 {x+190-(x-205)*2},90 {x+190-(x-205)*2},300" fill="none" stroke="{OL}" stroke-width="40" stroke-linecap="round"/>' if False else ''
t += f'<path d="M210,310 C200,70 400,70 390,310" fill="none" stroke="{OL}" stroke-width="44" stroke-linecap="round"/><path d="M210,310 C200,70 400,70 390,310" fill="none" stroke="#E8DAB9" stroke-width="28" stroke-linecap="round"/>'
t += f'<path d="M150,310 C135,40 465,40 450,310" fill="none" stroke="{OL}" stroke-width="44" stroke-linecap="round"/><path d="M150,310 C135,40 465,40 450,310" fill="none" stroke="#F3E8CF" stroke-width="28" stroke-linecap="round"/>'
t += rpoly([(70,280),(530,280),(560,760),(40,760)],22,'#F6ECD4')
t += f'<path d="M78,300 L60,740 L120,740 L130,300Z" fill="#E6D6B2"/>'
t += f'<path d="M80,322 L520,322" stroke="{OL}" stroke-width="4" stroke-dasharray="14 10" fill="none"/>'
t += hl('M470,360 L490,600',10)
em=open(os.path.join(os.path.dirname(LOGO),'vanilla-shop-emblem-savor-the-calm_black.svg')).read()
em_inner=re.sub(r'^.*?<svg[^>]*>','',em,flags=re.S).replace('</svg>','')
em_inner=re.sub(r'<title>.*?</title>','',em_inner).replace('#000000','#1B1A22')
t += f'<svg x="145" y="370" width="310" height="310" viewBox="0 0 250 250">{em_inner}</svg>'

open(f'{P}/vec/tote-bag.svg','w').write(svg(600,800,t))

# ---------------- mojito garnishes (over drink PNGs 652x1101) ----------------
def drink(png, garnish):
    return svg(720,1101, f'<image href="{png}" x="68" y="0" width="652" height="1101"/>' + garnish)
mint = lambda x,y,r: f'<g transform="translate({x},{y}) rotate({r})"><path d="M0,0 C20,-40 70,-50 90,-30 C70,0 30,20 0,0Z" fill="#3FA34D" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/><path d="M8,-4 C35,-20 60,-28 80,-30" fill="none" stroke="#1F6B2C" stroke-width="4" stroke-linecap="round"/></g>'
straw = ('<g transform="translate(140,250)">'
  '<path d="M0,-70 C45,-80 75,-40 62,10 C50,60 10,80 0,80 C-10,80 -50,60 -62,10 C-75,-40 -45,-80 0,-70Z" fill="#E2263A" stroke="#1B1A22" stroke-width="7"/>'
  + ''.join(f'<ellipse cx="{x}" cy="{y}" rx="4" ry="6" fill="#FFE27A"/>' for x,y in [(-30,-30),(0,-40),(30,-30),(-40,5),(-12,0),(18,-2),(42,8),(-25,35),(5,40),(28,35),(0,65)])
  + '<path d="M-40,-66 L-20,-90 L0,-74 L20,-92 L40,-66 L10,-62 L0,-58 L-10,-62Z" fill="#3FA34D" stroke="#1B1A22" stroke-width="6" stroke-linejoin="round"/>'
  + '<path d="M-38,-20 Q-44,10 -30,40" fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round" opacity=".85"/></g>')
kiwi = ('<g transform="translate(140,252)"><circle r="78" fill="#8A6A3C" stroke="#1B1A22" stroke-width="7"/><circle r="64" fill="#8CC63F"/>'
  '<circle r="26" fill="#EEF5CC"/>' + ''.join(f'<ellipse cx="{38*math.cos(a):.1f}" cy="{38*math.sin(a):.1f}" rx="3.5" ry="7" transform="rotate({math.degrees(a)+90:.0f},{38*math.cos(a):.1f},{38*math.sin(a):.1f})" fill="#1B1A22"/>' for a in [i*math.pi/7 for i in range(14)])
  + ''.join(f'<path d="M{28*math.cos(a):.1f},{28*math.sin(a):.1f} L{60*math.cos(a):.1f},{60*math.sin(a):.1f}" stroke="#B5DD6A" stroke-width="3"/>' for a in [i*math.pi/7+.2 for i in range(14)]) + '</g>')
lime = ('<g transform="translate(140,252)"><circle r="78" fill="#4E9A2A" stroke="#1B1A22" stroke-width="7"/><circle r="66" fill="#F2F7C8"/><circle r="60" fill="#B8DC4E"/>'
  + ''.join(f'<path d="M0,0 L{58*math.cos(a):.1f},{58*math.sin(a):.1f}" stroke="#F2F7C8" stroke-width="6"/>' for a in [i*math.pi/4 for i in range(8)]) + '<circle r="9" fill="#F2F7C8"/></g>')
open(f'{P}/vec/strawberry-mojito.svg','w').write(drink('../items/strawberry-mojito.png', mint(160,170,-120)+straw))
open(f'{P}/vec/kiwi-mojito.svg','w').write(drink('../items/kiwi-mojito.png', mint(180,170,-120)+mint(120,180,-70)+kiwi))
open(f'{P}/vec/classic-mojito.svg','w').write(drink('../items/classic-mojito.png', mint(190,165,-125)+mint(120,175,-65)+mint(160,150,-95)+lime))
print('ok')
