import sys, re, json, math, heapq, xml.etree.ElementTree as ET
S = sys.argv[1]; LOGO = sys.argv[2]
V = f'{S}/video'
tpl = open(f'{V}/template.html').read()
def svg_fit(path, fill=None, w='100%'):
    s = open(path).read()
    s = re.sub(r'<title>.*?</title>', '', s)
    s = re.sub(r'width="[\d.]+" height="[\d.]+"', f'width="{w}" style="display:block;height:auto"', s, count=1)
    if fill: s = re.sub(r'fill="#[0-9A-Fa-f]{6}"', f'fill="{fill}"', s)
    return s
cacti = f'{S}/out/cacti-logo-red.svg'; vs = f'{LOGO}/vanilla-shop-logo.svg'
bld = open(f'{S}/out/building.svg').read().replace('width="1600" height="1200"', 'width="1600" height="1200" style="display:block"')
mp = open(f'{S}/out/map.svg').read()
meta = json.load(open(f'{S}/out/map.json'))
# ---- geometry from OSM for labels and route
PIN = (6.90933, 79.86014); SIZE, SPAN = meta['size'], meta['span']
k = math.cos(math.radians(PIN[0]))
P = lambda la, lo: (SIZE/2 + (lo-PIN[1])*111320*k*SIZE/SPAN, SIZE/2 - (la-PIN[0])*110574*SIZE/SPAN)
r = ET.parse(f'{S}/osm/map.osm').getroot()
nodes = {n.get('id'): P(float(n.get('lat')), float(n.get('lon'))) for n in r.iter('node')}
adj = {}; smf = []; museum = None
for w in r.iter('way'):
    t = {x.get('k'): x.get('v') for x in w.findall('tag')}
    ids = [n.get('ref') for n in w.findall('nd') if n.get('ref') in nodes]
    if t.get('name') == 'National Museum of Colombo':
        pts = [nodes[i] for i in ids]; museum = (sum(p[0] for p in pts)/len(pts), sum(p[1] for p in pts)/len(pts))
    if t.get('highway') in ('trunk','primary','secondary','tertiary','residential','unclassified','trunk_link','primary_link','secondary_link','living_street'):
        if t.get('name') == 'Sir Marcus Fernando Mawatha': smf.append(ids)
        for a, b in zip(ids, ids[1:]):
            d = math.dist(nodes[a], nodes[b]); adj.setdefault(a, []).append((b, d)); adj.setdefault(b, []).append((a, d))
def near(p): return min(adj, key=lambda n: math.dist(nodes[n], p))
def dij(s, g):
    dist = {s: 0}; prev = {}; h = [(0, s)]
    while h:
        d, u = heapq.heappop(h)
        if u == g: break
        if d > dist[u]: continue
        for v, w in adj[u]:
            if d+w < dist.get(v, 1e18): dist[v] = d+w; prev[v] = u; heapq.heappush(h, (d+w, v))
    path = [g]
    while path[-1] != s: path.append(prev[path[-1]])
    return [nodes[i] for i in reversed(path)]
start_n = near((520, 300)); pin_n = near(tuple(meta['pin']))
route = dij(start_n, pin_n) + [tuple(meta['pin'])]
route_d = 'M' + 'L'.join(f'{x:.1f},{y:.1f}' for x, y in route)
# smf label anchor: segment nearest to (760,800)
best = None
for ids in smf:
    for a, b in zip(ids, ids[1:]):
        m = ((nodes[a][0]+nodes[b][0])/2, (nodes[a][1]+nodes[b][1])/2)
        dd = math.dist(m, (1075, 1000))
        if best is None or dd < best[0]:
            ang = math.degrees(math.atan2(nodes[b][1]-nodes[a][1], nodes[b][0]-nodes[a][0]))
            if ang > 90: ang -= 180
            if ang < -90: ang += 180
            best = (dd, m, ang)
mj = {'pin': meta['pin'], 'museum': museum, 'smf': [best[1][0]+math.sin(math.radians(-best[2]))*85+40, best[1][1]+math.cos(math.radians(best[2]))*85+14, best[2]], 'start': nodes[start_n], 'focus': [(meta['pin'][0]+museum[0])/2, (meta['pin'][1]+museum[1])/2]}
STAR = '<svg class="star" style="left:{x}px;top:{y}px;width:{s}px;height:{s}px" viewBox="0 0 120 120"><path d="M60 0C64 40 80 56 120 60C80 64 64 80 60 120C56 80 40 64 0 60C40 56 56 40 60 0Z" fill="{c}" stroke="#151312" stroke-width="{sw}"/></svg>'
stars1 = ''.join(STAR.format(x=x, y=y, s=s, c=c, sw=sw) for x, y, s, c, sw in [(880,640,130,'#F2CB2E',3),(70,720,90,'#B3202E',0),(930,1600,80,'#151312',0),(800,230,70,'#151312',0)])
stars5 = ''.join(STAR.format(x=x, y=y, s=s, c=c, sw=sw) for x, y, s, c, sw in [(880,520,150,'#F2CB2E',3),(940,1640,90,'#F4EFE6',0),(760,1100,0,'#F4EFE6',0)])
PINSVG = '<svg viewBox="0 0 120 150" width="120" height="150"><ellipse cx="60" cy="146" rx="22" ry="6" fill="#151312" opacity=".35"/><path d="M60 146C60 146 8 86 8 54a52 52 0 01104 0c0 32-52 92-52 92z" fill="#B3202E" stroke="#151312" stroke-width="6"/><circle cx="60" cy="54" r="30" fill="#F4EFE6" stroke="#151312" stroke-width="5"/><text x="60" y="66" text-anchor="middle" font-family="Archivo Black" font-size="32" fill="#151312">48</text></svg>'
items = ['CACTI × THE VANILLA SHOP', 'POP-UP STORE', '11—13 DEC', 'SEARCH “ELEVARE” ON MAPS', '48 SIR MARCUS FERNANDO MW, COLOMBO 07']
tick = ''.join(f'<span>{s}</span><i>✦</i>' for s in items) * 2
out = (tpl.replace('%%CACTI_RED%%', svg_fit(cacti))
          .replace('%%CACTI_CREAM%%', svg_fit(cacti, '#F4EFE6'))
          .replace('%%VS_GREEN%%', svg_fit(vs))
          .replace('%%VS_CREAM%%', svg_fit(vs, '#F4EFE6'))
          .replace('%%BUILDING%%', bld).replace('%%MAP%%', mp).replace('%%ROUTE%%', route_d)
          .replace('%%MAPJSON%%', json.dumps(mj)).replace('%%PIN%%', PINSVG)
          .replace('%%STARS1%%', stars1).replace('%%STARS5%%', stars5).replace('%%TICKER%%', tick))
open(f'{V}/index.html', 'w').write(out)
print(mj, len(route), len(out)//1024, 'KB')
