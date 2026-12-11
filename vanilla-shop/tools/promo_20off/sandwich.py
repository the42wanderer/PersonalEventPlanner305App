import sys, math, random
P=sys.argv[1]; OL='#1B1A22'
def pg(pts, fill, sw=6, extra=''):
    return f'<path d="M{"L".join(f"{x:.1f},{y:.1f}" for x,y in pts)}Z" fill="{fill}" stroke="{OL}" stroke-width="{sw}" stroke-linejoin="round" {extra}/>'
def lerp(a,b,t): return (a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t)
def band(a,b,y0,y1,fill,sw=6): return pg([(a[0],a[1]+y0),(b[0],b[1]+y0),(b[0],b[1]+y1),(a[0],a[1]+y1)],fill,sw)
def wavy(a,b,y,amp,n,fill,depth):
    pts=[(a[0],a[1]+y)]
    for i in range(n+1):
        t=i/n; x,yy=lerp(a,b,t); pts.append((x+0, yy+y+depth+(amp if i%2 else -amp*0.3)))
    pts.append((b[0],b[1]+y))
    return pg(pts,fill)
def sandwich(kind, rnd):
    T1,T2,T3=(110,250),(640,300),(300,110)
    BR,LT,FI,BR2=34,24,44,30   # bread, lettuce, filling, bread
    fc={'chicken':'#F1E2BF','soya':'#7A4729','egg':'#FFFFFF'}[kind]
    g=''
    for (a,b,shade) in ((T3,T1,1),(T1,T2,0)):
        dk=lambda c: c if not shade else {'#D8994A':'#B97A35','#6DBE45':'#4E9A31','#F1E2BF':'#D9C79F','#7A4729':'#5C341D','#FFFFFF':'#E6E1D8','#F8C630':'#DDA91C','#E2412F':'#B9301F'}.get(c,c)
        y=0
        g+=band(a,b,y,y+BR,dk('#D8994A')); y+=BR
        g+=band(a,b,y,y+FI,dk(fc)); 
        if kind=='egg': g+=band(a,b,y,y+14,dk('#F8C630'))
        if kind=='soya': g+=band(a,b,y+FI-16,y+FI,dk('#E2412F'))
        y+=FI
        g+=wavy(a,b,y-6,10,14,dk('#6DBE45'),LT*0.6); y+=LT*0.6
        g+=band(a,b,y,y+BR2,dk('#D8994A')); y+=BR2
        if not shade:
            # decorations on front band
            for i in range(7):
                t=(i+.5)/7; x,yy=lerp(a,b,t); yb=yy+BR+FI*0.55
                if kind=='chicken':
                    g+=f'<path d="M{x-26},{yb} q6,-22 26,-18 q24,-2 24,18 q-4,24 -26,22 q-22,2 -24,-22z" fill="#EBD3A4" stroke="{OL}" stroke-width="5"/>'
                    g+=f'<path d="M{x-10},{yb+18} q4,16 10,0" fill="#FFFFFF" stroke="{OL}" stroke-width="4"/><circle cx="{x+6}" cy="{yb-4}" r="3" fill="#3A3330"/>'
                if kind=='soya':
                    g+=f'<path d="M{x-20},{yb-2} l8,-14 l18,-3 l12,12 l-6,16 l-20,3z" fill="#6A3B22" stroke="{OL}" stroke-width="4" stroke-linejoin="round"/>'
                if kind=='egg' and i%2==0:
                    g+=f'<circle cx="{x}" cy="{yb+4}" r="22" fill="#FFFFFF" stroke="{OL}" stroke-width="5"/><circle cx="{x}" cy="{yb+4}" r="11" fill="#F5A623" stroke="{OL}" stroke-width="3"/>'
            if kind=='egg':
                for t in (0.2,0.55,0.85):
                    x,yy=lerp(a,b,t); y0=yy+BR+10
                    g+=f'<path d="M{x-30},{y0} L{x+30},{y0} L{x+12},{y0+50} Q{x},{y0+66} {x-8},{y0+48}Z" fill="#F8C630" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
    # top face: crust + face
    g+=pg([T1,T2,T3],'#D8994A',7)
    c=((T1[0]+T2[0]+T3[0])/3,(T1[1]+T2[1]+T3[1])/3)
    inner=[lerp(p,c,0.16) for p in (T1,T2,T3)]
    g+=pg(inner,'#F8E4B0',0)
    g+=f'<path d="M{inner[2][0]-10},{inner[2][1]+40} L{inner[0][0]+60},{inner[0][1]-14}" stroke="#fff" stroke-width="8" stroke-linecap="round" opacity=".85"/>'
    g+=''.join(f'<circle cx="{c[0]+dx}" cy="{c[1]+dy}" r="4" fill="#E2BF78"/>' for dx,dy in [(-40,10),(20,-10),(60,20),(-10,30),(30,40)])
    return g
for kind in ('chicken','soya','egg'):
    body=f'<g transform="translate(250,-30) scale(.8)">{sandwich(kind,0)}</g><g transform="translate(0,90)">{sandwich(kind,1)}</g>'
    open(f'{P}/vec/{kind}-sandwich.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 560" width="800" height="560">{body}</svg>')
