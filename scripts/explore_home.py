"""Summaries for the Explore home page (S547 prototype; S542 D6 d): one small file, home.json, so the page draws its
shelf pictures and the Discover strip without loading the large event, exclusion and attribute files.

Called by build.py after the other outputs are written; reads them back from the output folder, and geo/base.json for
the land outline of the small world map. Standard library only.

home.json:
    ev      events per 25-year bin from 3500 BCE: [[bin start, count], ...] (bins with no event left out)
    otd     events with a month and a day ("on this day"): [month, day, start, end, name_en, name_zh, kind, polity]
    lin     the lineage shown (most members; earlier start on a tie)
    uni     the personal union shown (two members, both with a flag image; the longest)
    land    the land outline as an SVG path in a 320 x 156 Equal Earth frame
    ctry    today's countries: [code, x, y, polities, continent], the point the median of the places stored in it
    fam     per axis (languages, religions, peoples): the top-level terms with their polity counts, largest first
    gov     polities alive every 10 years by top-level government type: {from, step, keys, n: [[...], ...]}
    exc     the Not included page's reason groups with their counts
"""
import json, math, os, statistics

W, H = 320, 156
KIND = {'evt.political': 'pol', 'evt.constitutional': 'pol', 'evt.military': 'war', 'evt.territorial': 'ter',
        'evt.diplomatic': 'dip', 'evt.religious_cultural': 'soc', 'evt.economic': 'soc', 'evt.disaster': 'soc'}
# the Not included page's grouping of outcomes (explore.js XO)
XO = {'i1': 'dep', 'i2_t1': 'dep', 'i2_t2': 'dep', 'i2_t3': 'dep', 'i5_v1': 'dep', 'i5_v2': 'dep', 'i5_v3': 'dep', 'i3': 'brief',
      'i4': 'evid', 'filter': 'small', 'non_polity': 'nonp', 'removed': 'removed', 'defer': 'evid'}
CONT = {'oceania': ['reg.polynesia', 'reg.melanesia', 'reg.micronesia', 'reg.australia'],
        'asia': ['reg.southeast_asia', 'reg.east_asia', 'reg.south_asia', 'reg.central_asia', 'reg.north_asia', 'reg.west_asia'],
        'europe': ['reg.east_europe', 'reg.north_europe', 'reg.central_europe', 'reg.west_europe', 'reg.south_europe'],
        'africa': ['reg.north_africa', 'reg.east_africa', 'reg.central_africa', 'reg.west_africa', 'reg.south_africa'],
        'america': ['reg.south_america', 'reg.caribbean', 'reg.central_america', 'reg.north_america']}

def ee(lon, lat):
    """Equal Earth projection (Šavrič, Patterson, Jenny 2018) into the W x H frame."""
    A1, A2, A3, A4, M = 1.340264, -0.081106, 0.000893, 0.003796, math.sqrt(3) / 2
    l, p = math.radians(lon), math.radians(lat)
    th = math.asin(M * math.sin(p)); t2 = th * th; t6 = t2 ** 3
    x = 2 * math.sqrt(3) * l * math.cos(th) / (3 * (9 * A4 * t6 * t2 + 7 * A3 * t6 + 3 * A2 * t2 + A1))
    y = th * (A4 * t6 * t2 + A3 * t6 + A2 * t2 + A1)
    return (W / 2 + x * (W / 2) / 2.7066, H / 2 - y * (H / 2) / 1.3173)

def dp(pts, tol):
    """Douglas-Peucker simplification of a closed ring (iterative)."""
    if len(pts) < 5:
        return pts
    keep = [False] * len(pts); keep[0] = keep[-1] = True
    far = max(range(len(pts)), key=lambda i: (pts[i][0] - pts[0][0]) ** 2 + (pts[i][1] - pts[0][1]) ** 2)
    keep[far] = True
    stack = [(0, far), (far, len(pts) - 1)]
    while stack:
        a, b = stack.pop()
        (ax, ay), (bx, by) = pts[a], pts[b]; dx, dy = bx - ax, by - ay; L = math.hypot(dx, dy) or 1e-9
        i, d = None, tol
        for k in range(a + 1, b):
            dd = abs(dy * (pts[k][0] - ax) - dx * (pts[k][1] - ay)) / L
            if dd > d:
                i, d = k, dd
        if i is not None:
            keep[i] = True; stack += [(a, i), (i, b)]
    return [p for p, k in zip(pts, keep) if k]

def land_path(base):
    with open(base, encoding='utf-8') as f:
        topo = json.load(f)
    sx, sy = topo['transform']['scale']; tx, ty = topo['transform']['translate']
    arcs = []
    for a in topo['arcs']:
        x = y = 0; pts = []
        for dx, dy in a:
            x += dx; y += dy; pts.append((x * sx + tx, y * sy + ty))
        arcs.append(pts)
    def ring(ix):
        out = []
        for i in ix:
            pts = arcs[i] if i >= 0 else arcs[~i][::-1]
            out.extend(pts if not out else pts[1:])
        return out
    parts = []
    for g in topo['objects']['land']['geometries']:
        polys = [g['arcs']] if g['type'] == 'Polygon' else g['arcs'] if g['type'] == 'MultiPolygon' else []
        for poly in polys:
            for k, r in enumerate(poly):
                pts = [ee(lon, lat) for lon, lat in ring(r)]
                xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
                if (max(xs) - min(xs)) * (max(ys) - min(ys)) < (1.5 if k == 0 else 4):   # specks and small holes go
                    continue
                q = []
                for x, y in dp(pts, 0.35):
                    p = (round(x * 2) / 2, round(y * 2) / 2)
                    if not q or p != q[-1]:
                        q.append(p)
                if len(q) < 4:
                    continue
                f = lambda v: ('%.1f' % v).rstrip('0').rstrip('.')
                parts.append('M' + 'L'.join(f'{f(x)} {f(y)}' for x, y in q) + 'Z')
    return ''.join(parts)

def write(out, repo, present):
    J = lambda n: json.load(open(os.path.join(out, n), encoding='utf-8'))
    index, vocab, events = J('index.json'), J('vocab.json'), J('events.json')
    lineages, unions, attrs, excl = J('lineages.json'), J('unions.json'), J('attributes.json'), J('exclusions.json')
    by = {p['id']: p for p in index}
    etype = vocab.get('event_types', {})
    kind = lambda t: KIND.get(etype.get(t, {}).get('parent')) or KIND.get(t) or 'pol'
    home = {}
    # events: a density strip over 5,500 years
    bins = {}
    for e in events.values():
        b = (e['start'] + 3500) // 25 * 25 - 3500
        bins[b] = bins.get(b, 0) + 1
    home['ev'] = sorted([b, n] for b, n in bins.items())
    # on this day
    otd = []
    for e in sorted(events.values(), key=lambda e: (e.get('month') or 0, e.get('day') or 0, e['start'])):
        if e.get('month') and e.get('day'):
            pid = next((x['id'] for x in e.get('polities') or [] if x['id'] in by), None)
            otd.append([e['month'], e['day'], e['start'], e.get('end'), e['name_en'], e.get('name_zh') or '', kind(e['type']), pid])
    home['otd'] = otd
    # the lineage and the union shown
    lin = max(lineages, key=lambda k: (len(lineages[k]['members']), -by[lineages[k]['members'][0]]['start']))
    home['lin'] = lin
    pairs = [(k, u) for k, u in unions.items() if len({m['id'] for m in u['members']}) == 2
             and all(by.get(m['id'], {}).get('flag') for m in u['members'])]
    home['uni'] = max(pairs, key=lambda kv: ((kv[1].get('end') or present) - kv[1]['start'], kv[0]))[0] if pairs else None
    # a small world map: land, and one point for each of today's countries
    home['land'] = land_path(os.path.join(repo, 'geo', 'base.json'))
    places = vocab.get('places', {})
    at = {}
    for v in places.values():
        if v.get('country') and v.get('lat') is not None:
            at.setdefault(v['country'], []).append((v['lon'], v['lat']))
    n = {}
    for p in index:
        for c in p.get('countries') or []:
            n[c] = n.get(c, 0) + 1
    cont_of = {r: c for c, rs in CONT.items() for r in rs}
    ctry = []
    for c, k in sorted(n.items()):
        pts = at.get(c)
        if not pts:
            caps = [places[p['capital']] for p in index if c in (p.get('countries') or []) and p.get('capital') in places
                    and places[p['capital']].get('lat') is not None]
            pts = [(v['lon'], v['lat']) for v in caps]
        if not pts:
            continue
        x, y = ee(statistics.median(p[0] for p in pts), statistics.median(p[1] for p in pts))
        cont = vocab.get('countries', {}).get(c, {}).get('continent') or 'none'
        ctry.append([c, round(x, 1), round(y, 1), k, cont])
    home['ctry'] = ctry
    # language, religion and people families: polities in each top-level term's subtree (as the tree pages count)
    fam = {}
    for ax, attr, voc in (('languages', 'language', 'languages'), ('religions', 'religion', 'religions'), ('peoples', 'ethnic_group', 'ethnic_groups')):
        V = vocab.get(voc, {})
        def top(t):
            seen = set()
            while V.get(t, {}).get('parent') and t not in seen:
                seen.add(t); t = V[t]['parent']
            return t
        s = {}
        for t, rows in attrs.get(attr, {}).items():
            s.setdefault(top(t), set()).update(r[0] for r in rows)
        fam[ax] = sorted(([t, len(v)] for t, v in s.items()), key=lambda x: -x[1])
    home['fam'] = fam
    # government types over time: the row in force each tenth year, by top-level type
    G = vocab.get('government_types', {})
    gtop = lambda t: G.get(t, {}).get('parent') or t
    keys = ['gov.mon', 'gov.rep', 'gov.auth', 'gov.confed.tribal', 'gov.theocracy', 'gov.provisional']
    rows = {}
    for t, rs in attrs.get('government_type', {}).items():
        for pid, _, s, e, _p in rs:
            p = by.get(pid)
            if p:
                rows.setdefault(pid, []).append((p['start'] if s is None else s, (p.get('end') if e is None else e), gtop(t)))
    lo, step = -3000, 10
    years = list(range(lo, present + 1, step))
    cnt = [[0] * len(keys) for _ in years]
    for pid, rs in rows.items():
        for s, e, g in rs:
            e = present if e is None else e
            if g not in keys:
                continue
            j = keys.index(g)
            for i in range(max(0, -(-(s - lo) // step)), len(years)):
                if years[i] > e:
                    break
                cnt[i][j] += 1
    home['gov'] = {'from': lo, 'step': step, 'keys': keys, 'n': cnt}
    # not included: the reason groups
    ex = {}
    for x in excl:
        g = XO.get(x.get('outcome'), 'dep')
        ex[g] = ex.get(g, 0) + 1
    home['exc'] = [[g, ex[g]] for g in ('dep', 'brief', 'evid', 'small', 'nonp', 'removed') if g in ex]
    with open(os.path.join(out, 'home.json'), 'w', encoding='utf-8', newline='\n') as f:
        json.dump(home, f, ensure_ascii=False, separators=(',', ':'))
    return os.path.getsize(os.path.join(out, 'home.json'))

if __name__ == '__main__':
    import sys
    here = os.path.dirname(os.path.abspath(__file__)); repo = os.path.dirname(here)
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(repo), 'build', 'data')
    print('home.json', write(out, repo, json.load(open(os.path.join(out, 'meta.json')))['present_year']), 'bytes')
