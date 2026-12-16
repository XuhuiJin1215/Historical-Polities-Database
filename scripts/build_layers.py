"""Stage 5g (S529): the data-dependent map layers in geo/, built from Cliopatria, Natural Earth and our data.

Run from the repo root after build_maps.py, and again whenever a crosswalk row's `hatch_years` changes (schema v1.30) or
shapes are added to or taken from the crosswalk (the grid of "Who ruled here?" lists shape numbers only, so other data edits
need only build.py):

    python scripts/build_layers.py --clio PATH/cliopatria.geojson --ne DIR_WITH_NATURAL_EARTH_GEOJSON
                                   [--mapshaper PATH] [--keep 4%]

Needs: shapely (pip) and mapshaper (npm); Natural Earth `ne_50m_admin_0_countries.geojson` (public domain). Writes:
    geo/pieces.csv       one row per piece and run of years: g (the piece's number, from 100001), src (the Cliopatria shape it
                         is cut from), polity_id, kind (core = solid, hatch = the hatched layer), country (ISO code of the
                         present-day country the hatched piece lies in; empty for land outside any), home (the home codes),
                         from, to, area_km2 (measured on the original geometry, Equal Earth), label point
    geo/pieces/eNN.json  TopoJSON, object "shapes", the pieces alive in each era (id = g), simplified as geo/eras/
    geo/here/X_Y.json    "Who ruled here?": per 10-degree tile, the shapes (k) and pieces (g) whose original geometry holds
                         the centre of each half-degree cell; the site turns them into polities and years with maps.json
    geo/manifest.json    gains `pieces` and `here`
The split (S529, S527 D10, S523 D12): a shape of a row with hatch_years is cut, in those years, by the home countries
(Natural Earth polygons of the countries of the polity's capitals in the year, or the codes after '=') grown by HOME_BUFFER
degrees, so that a border drawn a little differently by Cliopatria and Natural Earth leaves no sliver; the part inside stays
solid (core), the rest is hatched, one piece per present-day country (for the hover card's administrations). S531 (D3): a home
code '@YEAR' is the row's own shape alive in that year (the German Empire's 1913 extent, Israel's 1949-55 armistice lines),
for realms whose own land and occupied land lie in the same present-day country.
"""
import argparse, collections, csv, json, math, os, subprocess, sys, tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import maps
from build_maps import (ERAS, era_id, run, label_point, check_areas, topo_features, PRESENT_FROM, FIT_MAX, restore_islands,
                        check_islands)
from validate import parse_hatch_years

HOME_BUFFER = 0.25          # degrees (about 25 km): the home countries grown, so border slivers stay solid
OWN_BUFFER = 0.01          # degrees: an '@YEAR' home (the row's own shape) grown by about 1 km only (S531)
MIN_SPLIT = 1000            # km²: a shape whose land outside home is smaller than this (and < 1 %) is not split
MIN_PIECE = 0.5             # km²: smaller hatched pieces are dropped (Gibraltar, 6.8 km², stays)
G0 = 100001                 # the first piece number (Cliopatria shapes are numbered 1..13,797)
CELL, TILE = 0.5, 10        # "Who ruled here?": half-degree cells in ten-degree tiles


def ee_area(geom):
    """Area in km² on the Equal Earth projection (equal-area), from lon/lat geometry."""
    import numpy as np, shapely
    A1, A2, A3, A4, M = 1.340264, -0.081106, 0.000893, 0.003796, math.sqrt(3) / 2
    def proj(xy):
        lon, lat = np.radians(xy[:, 0]), np.radians(xy[:, 1])
        p = np.arcsin(M * np.sin(lat)); p2 = p * p; p6 = p2 ** 3
        x = lon * np.cos(p) / (M * (A1 + 3 * A2 * p2 + p6 * (7 * A3 + 9 * A4 * p2)))
        y = p * (A1 + A2 * p2 + p6 * (A3 + A4 * p2))
        return np.column_stack([x * 6371.0088, y * 6371.0088])
    return shapely.transform(geom, proj).area


def load_clio(path, shapes):
    from shapely.geometry import shape
    key = {(s['name'], s['from'], s['to']): s['k'] for s in shapes}
    out = {}
    from build_maps import apply_corrections
    with open(path, encoding='utf-8') as f:
        feats = json.load(f)['features']
    apply_corrections(feats)                    # S530: the same corrections as build_maps.py
    if True:
        for ft in feats:
            p = ft['properties']
            k = key.get((p['Name'], p['FromYear'], p['ToYear']))
            if k is None:
                continue
            g = shape(ft['geometry'])
            out[k] = g if g.is_valid else g.buffer(0)
    return out


def load_countries(ne):
    from shapely.geometry import shape
    out = {}
    with open(os.path.join(ne, 'ne_50m_admin_0_countries.geojson'), encoding='utf-8') as f:
        for ft in json.load(f)['features']:
            p = ft['properties']; g = shape(ft['geometry'])
            g = g if g.is_valid else g.buffer(0)
            for c in (p['ADM0_A3'], p['ISO_A3_EH'], p['ISO_A3']):
                if c and c != '-99' and c not in out:
                    out[c] = g
    return out


def capital_countries(R, C, pid):
    """year -> frozenset of the countries holding the polity's capitals that year (any role)."""
    from shapely.geometry import Point
    from shapely.strtree import STRtree
    names = list(C); tree = STRtree([C[n] for n in names])
    def at(lon, lat):
        pt = Point(lon, lat)
        hits = [names[i] for i in tree.query(pt) if C[names[i]].contains(pt)]
        if hits:
            return hits[0]
        i = tree.nearest(pt)
        return names[i] if C[names[i]].distance(pt) < 0.5 else None
    caps = [(s, e, at(lon, lat)) for s, e, _, lon, lat, _ in R.caps[pid]]
    return caps


def split_pieces(R, G, C, shapes_by_k):
    """The pieces of every row with hatch_years: [(pid, k, home, kind, country, from, to, geometry)]."""
    from shapely.ops import unary_union
    from shapely.strtree import STRtree
    # one name per country polygon (S531: Natural Earth's ADM0 and ISO codes differ for Western Sahara, Palestine and South
    # Sudan; both keys made two identical hatched pieces); the code in vocab/countries.csv is preferred
    with open(os.path.join('vocab', 'countries.csv'), encoding='utf-8') as f:
        known = {row['id'] for row in csv.DictReader(f)}
    by_geom = {}
    for c in C:
        cur = by_geom.get(id(C[c]))
        if cur is None or (c in known and cur not in known):
            by_geom[id(C[c])] = c
    names = list(by_geom.values()); tree = STRtree([C[n] for n in names])
    home_cache, geo_cache, out = {}, {}, []
    core_km2, no_core, low_core = {}, [], []     # S533
    for r in R.T['crosswalk_cliopatria']:
        if not r.get('hatch_years') or r['draw'] != 'fill':
            continue
        pid, n = r['polity_id'], r['cliopatria_name']
        caps = capital_countries(R, C, pid)
        def home_of(y):
            hs = {c for s, e, c in caps if s <= y <= e and c}
            if not hs:              # no capital that year: the nearest year's
                near = min(caps, key=lambda c: min(abs(y - c[0]), abs(y - c[1])), default=None)
                hs = {near[2]} if near and near[2] else set()
            return frozenset(hs)
        for lo, hi, codes in parse_hatch_years(r['hatch_years']):
            for a, b, k in R._shapes(pid, n):
                for s0, s1 in R.spans[pid]:
                    x, y = max(a, lo, s0), min(b, hi, s1)
                    if x > y:
                        continue
                    runs = []           # (from, to, home) by year
                    for yy in maps._years(x, y):
                        h = frozenset(codes) if codes else home_of(yy)
                        if runs and runs[-1][2] == h and maps._next(runs[-1][1]) == yy:
                            runs[-1][1] = yy
                        else:
                            runs.append([yy, yy, h])
                    for f, t, h in runs:
                        if not h:
                            continue
                        key = (k, h)
                        if key not in geo_cache:
                            hk = (n, h) if any(c.startswith('@') for c in h) else h
                            if hk not in home_cache:   # S531 (D3): '@YEAR' = the row's own shape alive that year
                                own = [G[kk] for c in h if c.startswith('@') for a2, b2, kk in R._shapes(pid, n)
                                       if a2 <= int(c[1:]) <= b2]
                                if sum(c.startswith('@') for c in h) != len(own):
                                    sys.exit(f'hatch_years: {pid} {n}: a home @YEAR names no single shape of the row')
                                iso = [C[c] for c in h if c in C]   # own shapes share Cliopatria's borders: no
                                home_cache[hk] = unary_union(          # slack needed (a 0.25° one would swallow the
                                    ([unary_union(iso).buffer(HOME_BUFFER)] if iso else [])   # West Bank, the Golan)
                                    + [unary_union(own).buffer(OWN_BUFFER)])
                            HB, g = home_cache[hk], G[k]
                            rest = g.difference(HB)
                            ra = ee_area(rest) if not rest.is_empty else 0
                            if ra < MIN_SPLIT and ra < 0.01 * shapes_by_k[k]['area_km2']:
                                geo_cache[key] = None                  # nothing worth hatching: the shape stays whole
                            else:
                                parts, used = [], []
                                for i in tree.query(rest):
                                    c = names[i]
                                    if c in h:
                                        continue
                                    pg = rest.intersection(C[c])
                                    if not pg.is_empty and ee_area(pg) >= MIN_PIECE:
                                        parts.append((c, pg)); used.append(C[c])
                                left = rest.difference(unary_union(used)) if used else rest
                                # land between Cliopatria's and Natural Earth's coastlines: each bit joins the country piece
                                # it touches; a bit touching none is kept only if it is large (a territory Natural Earth lacks)
                                stray = []
                                for lp_ in (getattr(left, 'geoms', [left]) if not left.is_empty else []):
                                    if lp_.geom_type not in ('Polygon', 'MultiPolygon'):
                                        continue
                                    near = [j for j, (c, pg) in enumerate(parts) if pg.distance(lp_) < 0.02]
                                    if near:
                                        j = max(near, key=lambda j: parts[j][1].intersection(lp_.buffer(0.02)).area)
                                        parts[j] = (parts[j][0], parts[j][1].union(lp_))
                                    elif ee_area(lp_) >= 2000:
                                        stray.append(lp_)
                                if stray:
                                    parts.append(('', unary_union(stray)))
                                core = g.intersection(HB)
                                geo_cache[key] = (core, parts)
                                core_km2[key] = ee_area(core) if not core.is_empty else 0
                        gc = geo_cache[key]
                        if gc is None:
                            continue
                        core, parts = gc
                        share = core_km2[key] / max(shapes_by_k[k]['area_km2'], 1)
                        if core_km2[key] < MIN_PIECE:   # S533: a split must leave a solid core (P00528 1809-20 left none)
                            no_core.append((pid, n, k, ','.join(sorted(h)), f, t))
                        elif not codes:     # homes from the capitals: kept to list the years away from the usual home
                            low_core.append((pid, n, k, ','.join(sorted(h)), f, t, round(core_km2[key]), round(share, 3)))
                        out.append((pid, k, h, 'core', '', f, t, core))
                        for c, pg in parts:
                            out.append((pid, k, h, 'hatch', c, f, t, pg))
    # S533: a home taken from the capitals that differs from the row's usual home (a court in exile, a capital abroad) is
    # listed for review; such years usually want a fixed home ('=' codes), as P00528 1808-21 (Rio de Janeiro) did
    usual = collections.defaultdict(collections.Counter)
    for pid, n, k, h, f, t, km2, share in low_core:
        usual[(pid, n)][h] += t - f + 1
    for pid, n, k, h, f, t in no_core:
        usual[(pid, n)][h] += t - f + 1
    odd = [x for x in low_core if x[3] != usual[(x[0], x[1])].most_common(1)[0][0]]
    if odd:
        print(f'review (S533): {len(odd)} split runs whose capital-country home is not the row\'s usual one:')
        for x in odd:
            print('  %s %s shape %s home %s %s-%s core %s km² (%.1f %% of the shape)' % (*x[:7], 100 * x[7]))
    split_pieces.low_core = odd
    if no_core:
        sys.exit('build_layers: a split leaves no solid core (the home countries miss the shape; give the row a home '
                 'with "=" in hatch_years):\n' + '\n'.join(f'  {pid} {n} shape {k} home {h} {f}-{t}'
                                                          for pid, n, k, h, f, t in no_core))
    return out


def polys_only(g):
    from shapely.geometry import MultiPolygon, Polygon, GeometryCollection
    if g.is_empty:
        return None
    if isinstance(g, (Polygon, MultiPolygon)):
        return g
    ps = [x for x in getattr(g, 'geoms', []) if isinstance(x, (Polygon, MultiPolygon))]
    if not ps:
        return None
    flat = []
    for p in ps:
        flat += list(p.geoms) if isinstance(p, MultiPolygon) else [p]
    return MultiPolygon(flat)


def ranges(v):
    """[3, 4, 5, 9] -> [3, -2, 9]: a run of consecutive numbers as its first and minus the count that follows (shapes of one
    Cliopatria entity are numbered in a row, so a cell inside it for centuries lists one pair)."""
    out, i = [], 0
    while i < len(v):
        j = i
        while j + 1 < len(v) and v[j + 1] == v[j] + 1:
            j += 1
        out += [v[i], -(j - i)] if j > i else [v[i]]
        i = j + 1
    return out


def here_grid(G, items, out_dir):
    """items: [(id, geometry)]; writes one JSON per tile {cell: [ids]} (cell = row * cols + col inside the tile)."""
    import numpy as np, shapely
    n = int(TILE / CELL)
    cells = collections.defaultdict(lambda: collections.defaultdict(list))
    for gid, geom in items:
        if geom is None or geom.is_empty:
            continue
        x0, y0, x1, y1 = geom.bounds
        i0, i1 = int(math.floor((x0 + 180) / CELL)), int(math.floor((x1 + 180) / CELL))
        j0, j1 = int(math.floor((y0 + 90) / CELL)), int(math.floor((y1 + 90) / CELL))
        xs = np.arange(i0, i1 + 1); ys = np.arange(j0, j1 + 1)
        X, Y = np.meshgrid(xs, ys)
        lon = -180 + (X + .5) * CELL; lat = -90 + (Y + .5) * CELL
        inside = shapely.contains_xy(geom, lon.ravel(), lat.ravel())
        for i, j in zip(X.ravel()[inside], Y.ravel()[inside]):
            tx, ty = i // n, j // n
            cells[(int(tx), int(ty))][int((j % n) * n + (i % n))].append(int(gid))
    os.makedirs(out_dir, exist_ok=True)
    for fn in os.listdir(out_dir):
        if fn.endswith('.json'):
            os.remove(os.path.join(out_dir, fn))
    total = 0
    for (tx, ty), cs in sorted(cells.items()):
        body = {str(c): ranges(sorted(v)) for c, v in sorted(cs.items())}
        p = os.path.join(out_dir, f'{tx}_{ty}.json')
        with open(p, 'w', encoding='utf-8', newline='\n') as f:
            json.dump({'cell': CELL, 'tile': TILE, 'x': tx, 'y': ty, 'c': body}, f, separators=(',', ':'))
        total += os.path.getsize(p)
    return len(cells), total, sorted(f'{x}_{y}' for x, y in cells)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--clio', required=True)
    ap.add_argument('--ne', required=True, help='folder with ne_50m_admin_0_countries.geojson')
    ap.add_argument('--mapshaper', default='mapshaper')
    ap.add_argument('--keep', default='4%')
    ap.add_argument('--repo', default='.')
    a = ap.parse_args()
    repo = a.repo
    gdir = os.path.join(repo, 'geo')
    R = maps.Resolver(repo, 2026, pieces=False)
    shapes = maps._read(os.path.join(gdir, 'shapes.csv'))
    for s in shapes:
        s['k'], s['from'], s['to'], s['area_km2'] = int(s['k']), int(s['from']), int(s['to']), float(s['area_km2'])
    by_k = {s['k']: s for s in shapes}
    print('loading Cliopatria and Natural Earth …')
    G = load_clio(a.clio, shapes)
    C = load_countries(a.ne)
    # ---- 1. pieces
    raw = split_pieces(R, G, C, by_k)
    gid, rows, geoms = {}, [], {}
    for pid, k, h, kind, c, f, t, geom in sorted(raw, key=lambda x: (x[0], x[1], sorted(x[2]), x[3] != 'core', x[4], x[5])):
        geom = polys_only(geom)
        if geom is None:
            continue
        key = (pid, k, h, kind, c)
        if key not in gid:
            gid[key] = G0 + len(gid)
            geoms[gid[key]] = geom
        rows.append({'g': gid[key], 'src': k, 'polity_id': pid, 'kind': kind, 'country': c, 'home': ','.join(sorted(h)),
                     'from': f, 'to': t})
    area = {g: round(ee_area(geom)) for g, geom in geoms.items()}
    lp = {g: label_point(json.loads(json.dumps(geom.__geo_interface__))) for g, geom in geoms.items()}
    for r in rows:
        r['area_km2'] = area[r['g']]
        r['label_lon'], r['label_lat'] = lp[r['g']]
    print(f'pieces: {len(geoms)} geometries, {len(rows)} rows, '
          f'{sum(1 for r in rows if r["kind"] == "hatch")} hatched rows, {len({r["polity_id"] for r in rows})} polities')
    tmp = tempfile.mkdtemp(prefix='layers_')
    feats = [{'type': 'Feature', 'properties': {'k': g}, 'geometry': geom.__geo_interface__} for g, geom in sorted(geoms.items())]
    src = os.path.join(tmp, 'pieces.json')
    with open(src, 'w', encoding='utf-8') as f:
        json.dump({'type': 'FeatureCollection', 'features': feats}, f)
    simp = os.path.join(tmp, 'simp.json')
    run([a.mapshaper, '-i', src, '-simplify', a.keep, 'weighted', 'keep-shapes', '-o', simp, 'precision=0.001', 'format=geojson'])
    with open(simp, encoding='utf-8') as f:
        sfeats = {ft['properties']['k']: ft for ft in json.load(f)['features'] if ft.get('geometry')}
    # S530: fit the pieces to the base map's coast as build_maps.py fits the shapes; the contemporaries are the fitted shapes
    # of geo/eras/ (not the piece's own source shape) and the piece's siblings (the other pieces cut from the same shape)
    import coastfit
    from shapely.geometry import shape as _shape
    land = coastfit.Land(os.path.join(gdir, 'base.json'))
    restore_islands(feats, sfeats, land)            # S537: as build_maps.py (islands the simplification dropped)
    eg = {}
    for e in json.load(open(os.path.join(gdir, 'manifest.json'), encoding='utf-8'))['eras']:
        for k, g in coastfit.decode_topo(os.path.join(gdir, e['file']), 'shapes'):
            if k not in eg and by_k[k]['type'] == 'POLITY':
                eg[k] = g if g.is_valid else g.buffer(0)
    span = {}
    for r in rows:
        f0, t0 = span.get(r['g'], (r['from'], r['to']))
        span[r['g']] = (min(f0, r['from']), max(t0, r['to']))
    src_of = {r['g']: r['src'] for r in rows}
    meta = {k: (by_k[k]['name'], by_k[k]['from'], by_k[k]['to'] if by_k[k]['to'] < PRESENT_FROM else 9999) for k in eg}
    meta.update({g: (by_k[src_of[g]]['name'], span[g][0], span[g][1] if span[g][1] < PRESENT_FROM else 9999) for g in geoms})
    sib = collections.defaultdict(list)
    fam = collections.defaultdict(list)
    for (pid, k, h, kind, c), g in gid.items():
        fam[(k, h)].append(g)
    for gs in fam.values():
        for g in gs:
            sib[g] = [x for x in gs if x != g]
    pg = {g: _shape(ft['geometry']) for g, ft in sfeats.items()}
    pg = {g: (x if x.is_valid else x.buffer(0)) for g, x in pg.items()}
    # pieces lie on Natural Earth's countries (the same 1:50m data as the land), so a part with little land under it is a sea
    # sliver of Cliopatria's coarser coast: dropped, except in the rare stray pieces outside every country
    stray = {r['g'] for r in rows if r['kind'] == 'hatch' and not r['country']}
    fitted = coastfit.fit_many(pg, meta, land, others=eg, extra=sib, no_islands=set(pg) - stray)
    for g, geom in fitted.items():
        if geom is not None:
            sfeats[g]['geometry'] = geom
    print(f'coast fit: {len(fitted)} pieces')
    info = {r['g']: f'{r["polity_id"]} {r["kind"]} {r["country"]} from shape {r["src"]}' for r in rows}
    chk = [{'k': g, 'name': info[g], 'from': 0, 'to': 0, 'area_km2': area[g]} for g in geoms]
    check_areas(chk, sfeats, 'pieces fitted', limit=FIT_MAX)
    check_islands(feats, sfeats, chk, land)         # S537
    yrs = collections.defaultdict(list)
    for r in rows:
        yrs[r['g']].append((r['from'], r['to']))
    pdir = os.path.join(gdir, 'pieces')
    os.makedirs(pdir, exist_ok=True)
    era_tab = []
    for i, (s, e) in enumerate(ERAS):
        eid = era_id(i)
        fc = [{'type': 'Feature', 'properties': {'k': g}, 'geometry': sfeats[g]['geometry']} for g in sorted(geoms)
              if g in sfeats and any(f <= e and (t >= s or t >= PRESENT_FROM) for f, t in yrs[g])]
        eout = os.path.join(pdir, f'{eid}.json')
        if not fc:
            if os.path.exists(eout):
                os.remove(eout)
            continue
        ein = os.path.join(tmp, f'p{eid}.json')
        with open(ein, 'w', encoding='utf-8') as f:
            json.dump({'type': 'FeatureCollection', 'features': fc}, f)
        run([a.mapshaper, '-i', ein, '-o', eout, 'format=topojson', 'quantization=100000', 'id-field=k'])
        with open(eout, encoding='utf-8') as f:
            topo = json.load(f)
        obj = topo['objects'].pop(next(iter(topo['objects'])))
        for gg in obj.get('geometries', []):
            gg['id'] = gg.get('id', gg.get('properties', {}).get('k')); gg.pop('properties', None)
        topo['objects'] = {'shapes': obj}
        with open(eout, 'w', encoding='utf-8', newline='\n') as f:
            json.dump(topo, f, separators=(',', ':'))
        check_areas(chk, topo_features(topo), 'pieces ' + eid, limit=FIT_MAX)
        era_tab.append({'id': eid, 'file': f'pieces/{eid}.json', 'shapes': len(fc), 'bytes': os.path.getsize(eout)})
        print(f'pieces {eid}: {len(fc)}, {os.path.getsize(eout) / 1e6:.2f} MB')
    cols = ['g', 'src', 'polity_id', 'kind', 'country', 'home', 'from', 'to', 'area_km2', 'label_lon', 'label_lat']
    with open(os.path.join(gdir, 'pieces.csv'), 'w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, fieldnames=cols, lineterminator='\n')
        w.writeheader()
        w.writerows(sorted(rows, key=lambda r: (r['g'], r['from'])))
    # ---- 2. "Who ruled here?": every Cliopatria shape and every piece, by half-degree cell
    # S530: a cell counts when the original geometry or the drawn (coast-fitted) one holds its centre
    from shapely.ops import unary_union
    def both(a, b):
        return a if b is None else unary_union([a, b])
    drawn_p = {g: _shape(ft['geometry']) for g, ft in sfeats.items()}
    items = [(k, both(g, eg.get(k))) for k, g in sorted(G.items())] + [(g, both(x, drawn_p.get(g))) for g, x in sorted(geoms.items())]
    ntiles, nbytes, names = here_grid(G, items, os.path.join(gdir, 'here'))
    print(f'here: {ntiles} tiles, {nbytes / 1e6:.1f} MB')
    with open(os.path.join(gdir, 'manifest.json'), encoding='utf-8') as f:
        man = json.load(f)
    man['pieces'] = {'built_by': 'scripts/build_layers.py (S529; coast fit S530)', 'source': 'Natural Earth 1:50m admin 0 countries (public domain)',
                     'home_buffer_deg': HOME_BUFFER, 'geometries': len(geoms), 'rows': len(rows), 'eras': era_tab}
    man['here'] = {'cell_deg': CELL, 'tile_deg': TILE, 'tiles': ntiles, 'bytes': nbytes, 'dir': 'here/', 'names': names}
    with open(os.path.join(gdir, 'manifest.json'), 'w', encoding='utf-8', newline='\n') as f:
        json.dump(man, f, ensure_ascii=False, indent=1)


if __name__ == '__main__':
    main()
