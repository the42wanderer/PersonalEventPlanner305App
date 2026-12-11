import sys, math, json, xml.etree.ElementTree as ET
SRC, OUT = sys.argv[1], sys.argv[2]
PIN = (6.90933, 79.86014)
SIZE = 2000; SPAN = 900.0   # metres across
r = ET.parse(SRC).getroot()
nodes = {n.get('id'): (float(n.get('lat')), float(n.get('lon'))) for n in r.iter('node')}
k = math.cos(math.radians(PIN[0]))
def P(ll):
    x = (ll[1]-PIN[1])*111320*k; y = (ll[0]-PIN[0])*110574
    return (SIZE/2 + x*SIZE/SPAN, SIZE/2 - y*SIZE/SPAN)
ROAD = {'trunk':26,'primary':24,'secondary':18,'tertiary':14,'residential':10,'unclassified':10,'service':6,'living_street':8,'trunk_link':14,'primary_link':14,'secondary_link':12}
layers = {'park':[], 'bld':[], 'roadc':[], 'road':[], 'water':[]}
labels = []
museum = None
for w in r.iter('way'):
    t = {x.get('k'): x.get('v') for x in w.findall('tag')}
    pts = [P(nodes[n.get('ref')]) for n in w.findall('nd') if n.get('ref') in nodes]
    if len(pts) < 2: continue
    d = 'M' + 'L'.join(f'{x:.1f},{y:.1f}' for x, y in pts)
    hw = t.get('highway')
    if hw in ROAD:
        wd = ROAD[hw]*SIZE/2000
        layers['roadc'].append(f'<path d="{d}" stroke-width="{wd+6:.1f}"/>')
        layers['road'].append(f'<path d="{d}" stroke-width="{wd:.1f}"/>')
        if t.get('name') == 'Sir Marcus Fernando Mawatha': layers.setdefault('smf', []).append(f'<path d="{d}" stroke-width="{wd:.1f}"/>')
    elif t.get('leisure') in ('park','garden','pitch') or t.get('landuse') in ('grass','recreation_ground') or t.get('natural') in ('wood','scrub'):
        layers['park'].append(f'<path d="{d}Z"/>')
    elif t.get('natural') == 'water' or t.get('waterway'):
        layers['water'].append(f'<path d="{d}Z"/>')
    elif 'building' in t:
        layers['bld'].append(f'<path d="{d}Z"/>')
        if t.get('name') == 'National Museum of Colombo':
            museum = (sum(p[0] for p in pts)/len(pts), sum(p[1] for p in pts)/len(pts))
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {SIZE} {SIZE}" width="{SIZE}" height="{SIZE}">',
 '<rect width="100%" height="100%" fill="var(--m-bg,#E8E3D9)"/>',
 '<g fill="var(--m-park,#C9D3B4)">'+''.join(layers['park'])+'</g>',
 '<g fill="var(--m-water,#9DC3C8)">'+''.join(layers['water'])+'</g>',
 '<g fill="var(--m-bld,#D3CCBF)" stroke="var(--m-bldline,#BDB5A6)" stroke-width="1.5">'+''.join(layers['bld'])+'</g>',
 '<g fill="none" stroke="var(--m-casing,#151312)" stroke-linecap="round" stroke-linejoin="round">'+''.join(layers['roadc'])+'</g>',
 '<g fill="none" stroke="var(--m-road,#F7F3EA)" stroke-linecap="round" stroke-linejoin="round">'+''.join(layers['road'])+'</g>',
 '<g id="smf" fill="none" stroke="var(--m-hl,#F2CB2E)" stroke-linecap="round" stroke-linejoin="round">'+''.join(layers.get('smf',[]))+'</g>',
 '</svg>']
open(OUT, 'w').write(''.join(out))
json.dump({'pin': P(PIN), 'museum': museum, 'size': SIZE, 'span': SPAN}, open(OUT.replace('.svg', '.json'), 'w'))
print(P(PIN), museum, {k: len(v) for k, v in layers.items()})
