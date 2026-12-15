"""Stage 5b (S524): build the static map geometry in geo/ from Cliopatria and Natural Earth.

Run from the repo root, only when the Cliopatria release or the simplification changes (not after ordinary data edits:
the per-polity-year resolver runs in build.py and reads only the files written here):

    python scripts/build_maps.py --clio PATH/cliopatria_polities_only_v021.geojson --ne DIR_WITH_NATURAL_EARTH_GEOJSON
                                 [--mapshaper PATH] [--keep 4%]

Needs: shapely (pip) and mapshaper (npm). Since S530 the simplified shapes are fitted to the base map's coast
(scripts/coastfit.py) and a short list of corrections to Cliopatria's geometry is applied first (CORRECTIONS). Writes:
    geo/manifest.json   release, credits, simplification, the era table (id, years, file, size)
    geo/shapes.csv      one row per Cliopatria row (POLITY and RELATION): k, name, type, from, to, area_km2, wikidata,
                        label point, era files
    geo/eras/eNN.json   TopoJSON, object "shapes": every shape alive in the era (a shape spanning two eras is in both); id = k
    geo/base.json       TopoJSON, objects "land", "lakes", "rivers" (Natural Earth 1:50m, public domain)
Coordinates are WGS84 longitude/latitude; the site projects them (Equal Earth, S519 D2).
"""
import argparse, csv, json, os, subprocess, sys, tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

RELEASE = 'v0.2.1'
CREDIT_EN = 'Territories: Cliopatria v0.2.1 (Seshat Global History Databank), CC BY 4.0; base map: Natural Earth (public domain)'
CREDIT_ZH = '疆域：Cliopatria v0.2.1（Seshat全球历史数据库），CC BY 4.0；底图：Natural Earth（公有领域）'
PRESENT_FROM = 2024          # Cliopatria's last year: a shape ending in 2024 stands for the present (S523)
# Eras: chosen so each file stays under about 2 MB, 0.45 MB gzipped (GitHub Pages serves gzip)
ERAS = [(-3400, -1001), (-1000, -501), (-500, -1), (1, 499), (500, 699), (700, 899), (900, 1149), (1150, 1349), (1350, 1499),
        (1500, 1649), (1650, 1779), (1780, 1859), (1860, 1913), (1914, 1945), (1946, 2026)]
# S530: corrections to Cliopatria v0.2.1's geometry, applied before anything else, in list order (the shape's area is scaled
# to match). (name, from, to, action, box lon0 lat0 lon1 lat1 | year, reason[, (other name, from, to)]):
#   'drop'  removes the parts whose label point lies in the box;
#   'move'  also adds them to the other shape (S530 D4 b);
#   'split' (S531) cuts the shape at the year into two rows, from-(year-1) and year-to, with the same geometry, so a later
#           entry can change one of them (geo/shapes.csv then has one row more);
#   'copy'  (S531) gives the shape the other shape's geometry and area (a snapshot Cliopatria filled with the wrong place);
#   'add'   (S531) joins the other shape's geometry to this one.
# Each was checked against history and the neighbouring snapshots (S530 report section 2, S531 report section 3).
CORRECTIONS = [
    ('Republic of China', 1950, 2023, 'move', (108.0, 17.5, 111.5, 20.5),
     'Hainan: taken by the PRC in April-May 1950, yet kept in the Republic of China to 2023 (the 2024 shape is Taiwan only) '
     'and missing from the PRC 1950-52 shape (the PRC holds it from 1953)',
     ("People's Republic of China", 1950, 1952)),
    # S531 (cross-check, D1 a, D2 a, D5 a)
    # Cliopatria swapped the 1895-97 geometries of Iran and the Dutch East Indies (and the Netherlands composite took Iran)
    ('Dutch East Indies', 1895, 1897, 'copy', None,
     "the 1895-97 snapshot is Iran; the Indies' parts sit in Qajar Iran's 1895-97 snapshot", ('Qajar Dynasty', 1895, 1897)),
    ('Dutch East Indies', 1895, 1897, 'drop', (43.0, 24.0, 64.0, 40.0), 'the piece of Iran that came with the parts'),
    ('Qajar Dynasty', 1895, 1897, 'copy', None,
     "the 1895-97 snapshot is the Dutch East Indies (61 parts from Sumatra to New Guinea), not Iran; Iran's 1880-94 and "
     '1898-1914 shapes are identical, so the 1880-94 one is used', ('Qajar Dynasty', 1880, 1894)),
    ('(Netherlands)', 1895, 1897, 'drop', (43.0, 24.0, 64.0, 40.0), 'Iran drawn as the Netherlands\' colony in 1895-97'),
    ('(Netherlands)', 1895, 1897, 'add', None, 'the Dutch East Indies of 1895-97 (from the swapped snapshot)',
     ('Dutch East Indies', 1895, 1897)),
    ('Gran Colombia', 1824, 1829, 'drop', (-70.0, -23.5, -57.0, -9.5),
     'Upper Peru (Bolivia, independent from August 1825) drawn inside Gran Colombia; the 1819-23 and 1830- shapes lack it'),
    ('Republic of Sudan', 1992, 2013, 'split', 2012, 'South Sudan became independent on 9 July 2011'),
    ('Republic of Sudan', 2012, 2013, 'copy', None,
     "South Sudan kept inside Sudan to 2013 (Cliopatria's South Sudan starts in 2014); Sudan's 2014 shape is used",
     ('Republic of Sudan', 2014, 2023)),
    ('Republic of Indonesia', 1950, 1952, 'drop', (135.0, -9.5, 141.5, -0.5),
     'West New Guinea was Dutch until October 1962 (UN administration to May 1963); Cliopatria has no shape for it, so it '
     'is left bare'),
    ('Republic of Indonesia', 1953, 1959, 'drop', (135.0, -9.5, 141.5, -0.5), 'West New Guinea Dutch until 1962'),
    ('Republic of Indonesia', 1960, 1975, 'split', 1963, 'West New Guinea under Indonesia from May 1963'),
    ('Republic of Indonesia', 1960, 1962, 'drop', (135.0, -9.5, 141.5, -0.5), 'West New Guinea Dutch until 1962'),
    ('United Arab Republic', 1960, 1966, 'split', 1962, 'Syria left the United Arab Republic in September 1961'),
    ('United Arab Republic', 1962, 1966, 'drop', (35.5, 32.0, 42.5, 37.5),
     'Syria kept inside the UAR (Egypt kept the name to 1971) after its 1961 secession'),
    ('Republic of Pisa', 1260, 1394, 'split', 1285, 'Corsica passed to Genoa after Meloria (1284)'),
    ('Republic of Pisa', 1285, 1394, 'split', 1326, "Pisa's Sardinian lands fell to Aragon in 1323-26"),
    ('Republic of Pisa', 1285, 1325, 'drop', (8.4, 41.3, 9.7, 43.1), "Corsica: Genoese after Meloria (Genoa's shape has it)"),
    ('Republic of Pisa', 1326, 1394, 'drop', (8.0, 38.8, 9.9, 43.1),
     "Corsica (Genoese) and Sardinia (Aragonese from 1323-26; Aragon's and Arborea's shapes have it); Elba stays Pisan"),
    ('Chola Empire', 1056, 1093, 'split', 1070, 'Vijayabahu I took Polonnaruwa from the Cholas in 1070'),
    ('Chola Empire', 1070, 1093, 'drop', (79.4, 5.8, 82.0, 10.0), 'northern Sri Lanka kept by the Cholas after 1070'),
    ('Kingdom of Sardinia', 1800, 1813, 'drop', (6.5, 43.7, 9.3, 46.5),
     "Piedmont: French from June 1800, annexed 1802; the House of Savoy kept only the island (France's shape has Piedmont)"),
    ('Republic of Genoa', 1748, 1793, 'split', 1769, 'Corsica: sold to France in 1768, conquered 1769'),
    ('Republic of Genoa', 1769, 1793, 'drop', (8.4, 41.3, 9.7, 43.1), "Corsica kept by Genoa after 1768 (France's shape has it)"),
    ('Commonwealth of Australia', 1946, 2023, 'move', (154.0, -7.0, 156.5, -4.5),
     'Bougainville and Buka (Territory of New Guinea, then Papua New Guinea) drawn inside Australia; PNG 1976- has them, '
     'PNG 1946-75 lacks them', ('Papua New Guinea', 1946, 1975)),
    ('Netherlands', 1871, 1916, 'split', 1890, 'the personal union with Luxembourg ended in November 1890'),
    ('Netherlands', 1890, 1916, 'drop', (5.7, 49.4, 6.6, 50.2), 'Luxembourg drawn inside the Netherlands after 1890'),
    ('Huns', 397, 406, 'drop', (37.0, 36.0, 47.0, 41.5),
     'Armenia held for ten years after the raid of 395-96, which left no rule there (medium confidence)'),
    ('Ukraine', 1992, 2023, 'split', 2014, 'Crimea occupied and annexed by Russia in 2014'),
    ('Ukraine', 2014, 2023, 'drop', (32.4, 44.3, 36.7, 46.3),
     "Crimea: in both Russia's 2014- shape and Ukraine's to 2023; drawn as occupied land (hatched for Russia, crosswalk "
     "hatch_years), as Cliopatria's own Ukraine 2024 shape leaves it out"),
]
RIVER_MAX_RANK = 5           # Natural Earth scalerank: the major rivers only
LAKE_MAX_RANK = 4


def era_id(i):
    return f'e{i + 1:02d}'


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        sys.exit(f'failed: {" ".join(cmd)}\n{r.stderr}')
    return r


def label_point(geom):
    """A point well inside the largest part (pole of inaccessibility), for a label."""
    from shapely.geometry import shape
    from shapely.ops import polylabel
    g = shape(geom)
    if not g.is_valid:
        g = g.buffer(0)
    parts = list(getattr(g, 'geoms', [g]))
    big = max(parts, key=lambda p: p.area)
    try:
        pt = polylabel(big, tolerance=max(0.01, (big.area ** 0.5) / 200))
    except Exception:
        pt = big.representative_point()
    if not big.contains(pt):
        pt = big.representative_point()
    return round(pt.x, 3), round(pt.y, 3)


def ring_area_km2(geom):
    """Area of a (multi)polygon from its rings (outer minus holes), sinusoidal km²; invalid rings are not repaired, so a ring
    that runs along another polity's border shows up as a too-large area."""
    import math
    def ring(r):
        s = 0.0
        pts = [(math.radians(x) * 6371.0088 * math.cos(math.radians(y)), math.radians(y) * 6371.0088) for x, y in r]
        for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
            s += x1 * y2 - x2 * y1
        return abs(s) / 2
    polys = [geom['coordinates']] if geom['type'] == 'Polygon' else geom['coordinates'] if geom['type'] == 'MultiPolygon' else []
    return sum(ring(p[0]) - sum(ring(h) for h in p[1:]) for p in polys if p)


def topo_features(topo):
    """Decode a quantised TopoJSON (object "shapes") to {k: {'geometry': …}} as topojson-client does."""
    (sx, sy), (tx, ty) = topo['transform']['scale'], topo['transform']['translate']
    arcs = []
    for arc in topo['arcs']:
        x = y = 0; pts = []
        for dx, dy in arc:
            x += dx; y += dy; pts.append((x * sx + tx, y * sy + ty))
        arcs.append(pts)
    def ring(ix):
        pts = []
        for i in ix:
            a = arcs[i] if i >= 0 else arcs[~i][::-1]
            pts += a if not pts else a[1:]
        return pts
    out = {}
    for g in topo['objects']['shapes']['geometries']:
        if g['type'] == 'Polygon':
            out[g['id']] = {'geometry': {'type': 'Polygon', 'coordinates': [ring(r) for r in g['arcs']]}}
        elif g['type'] == 'MultiPolygon':
            out[g['id']] = {'geometry': {'type': 'MultiPolygon', 'coordinates': [[ring(r) for r in p] for p in g['arcs']]}}
    return out


INFLATE_MAX = 1.3            # S527 (D9 a): a simplified shape over 5,000 km² may not exceed Cliopatria's area by more than 30 %
FIT_MAX = 1.6                # S530: after the coast fit (bare coastal land added) a shape may grow by up to 60 %


def check_areas(rows, feats, what, limit=INFLATE_MAX):
    """Compare every shape with Cliopatria's own area; stop if one is inflated (a broken ring), report the shrunken ones
    (small islands lose area under 4 % simplification: expected)."""
    up, down = [], 0
    for r in rows:
        ft = feats.get(r['k'])
        if not ft or r['area_km2'] < 5000:
            continue
        q = ring_area_km2(ft['geometry']) / r['area_km2']
        if q > limit:
            up.append((round(q, 2), r['k'], r['name'], r['from'], r['to']))
        elif q < 0.7:
            down += 1
    print(f'area check ({what}): {len(up)} inflated over {limit}x, {down} below 0.7x (small islands)')
    if up:
        sys.exit('inflated shapes:\n' + '\n'.join(map(str, sorted(up, reverse=True)[:30])))


def apply_corrections(feats):
    """S530: CORRECTIONS on the Cliopatria features (in place); returns the list of what was done."""
    from shapely.geometry import shape, box, mapping
    from shapely.ops import unary_union
    done = []
    def one(name, f0, t0):
        hit = [ft for ft in feats if ft['properties']['Name'] == name and ft['properties']['FromYear'] == f0
               and ft['properties']['ToYear'] == t0]
        if len(hit) != 1:
            sys.exit(f'correction: no single shape {name} {f0}-{t0} (has the Cliopatria release changed? review CORRECTIONS)')
        return hit[0]
    import copy as _copy
    for name, f0, t0, act, bx, why, *dest in CORRECTIONS:
        ft = one(name, f0, t0)
        if act == 'split':                                  # S531
            if not f0 < bx <= t0:
                sys.exit(f'correction: split year {bx} outside {name} {f0}-{t0}')
            new = _copy.deepcopy(ft)
            ft['properties']['ToYear'] = bx - 1; new['properties']['FromYear'] = bx
            feats.append(new)
            done.append({'name': name, 'from': f0, 'to': t0, 'action': act, 'year': bx, 'reason': why})
            print(f'correction: {name} {f0}-{t0} split at {bx}')
            continue
        if act == 'add':                                    # S531: the other shape's geometry joins this one
            src = one(*dest[0]); old_a = ring_area_km2(ft['geometry'])
            ft['geometry'] = json.loads(json.dumps(mapping(unary_union([shape(ft['geometry']), shape(src['geometry'])]))))
            ratio = ring_area_km2(ft['geometry']) / old_a; ft['properties']['Area'] = ft['properties']['Area'] * ratio
            done.append({'name': name, 'from': f0, 'to': t0, 'action': act, 'added_from': list(dest[0]),
                         'area_km2_after': round(ft['properties']['Area']), 'reason': why})
            print(f'correction: {name} {f0}-{t0}: geometry of {dest[0]} added, area x{ratio:.3f}')
            continue
        if act == 'copy':                                   # S531
            src = one(*dest[0])
            ft['geometry'] = _copy.deepcopy(src['geometry']); ft['properties']['Area'] = src['properties']['Area']
            done.append({'name': name, 'from': f0, 'to': t0, 'action': act, 'copied_from': list(dest[0]),
                         'area_km2_after': round(ft['properties']['Area']), 'reason': why})
            print(f'correction: {name} {f0}-{t0}: geometry of {dest[0]}')
            continue
        g = shape(ft['geometry']); B = box(*bx)
        parts = [p for p in getattr(g, 'geoms', [g])]
        kept = [p for p in parts if not B.contains(p.representative_point())]
        moved = [p for p in parts if B.contains(p.representative_point())]
        if act not in ('drop', 'move') or not moved:
            sys.exit(f'correction: nothing to {act} in {name} {f0}-{t0}')
        if act == 'move':
            tf = one(*dest[0]); tg = shape(tf['geometry'])
            if tg.intersects(unary_union(moved)):
                sys.exit(f'correction: {dest[0]} already holds part of what would be moved')
            t_old = ring_area_km2(tf['geometry'])
            tf['geometry'] = json.loads(json.dumps(mapping(unary_union([tg, *moved]))))
            tr = ring_area_km2(tf['geometry']) / t_old
            tf['properties']['Area'] = tf['properties']['Area'] * tr
            print(f'correction: {dest[0]}: {len(moved)} part(s) added, area x{tr:.4f}')
        old = ring_area_km2(ft['geometry'])
        ft['geometry'] = mapping(unary_union(kept))
        ft['geometry'] = json.loads(json.dumps(ft['geometry']))
        ratio = ring_area_km2(ft['geometry']) / old
        ft['properties']['Area'] = ft['properties']['Area'] * ratio
        done.append({'name': name, 'from': f0, 'to': t0, 'action': act, 'box': list(bx), 'parts_dropped': len(parts) - len(kept),
                     'area_km2_after': round(ft['properties']['Area']), 'reason': why,
                     **({'moved_to': list(dest[0])} if dest else {})})
        print(f'correction: {name} {f0}-{t0}: {len(parts) - len(kept)} part(s) dropped, area x{ratio:.3f}')
    feats.sort(key=lambda ft: (ft['properties']['Name'], ft['properties']['FromYear'], ft['properties']['ToYear']))
    return done


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--clio', required=True)
    ap.add_argument('--ne', required=True, help='folder with ne_50m_land/lakes/rivers_lake_centerlines .geojson')
    ap.add_argument('--mapshaper', default='mapshaper')
    ap.add_argument('--keep', default='4%', help='mapshaper -simplify percentage of vertices kept')
    ap.add_argument('--out', default='geo')
    a = ap.parse_args()
    out = a.out
    os.makedirs(os.path.join(out, 'eras'), exist_ok=True)
    tmp = tempfile.mkdtemp(prefix='maps_')

    with open(a.clio, encoding='utf-8') as f:
        feats = json.load(f)['features']              # POLITY rows and the RELATION rows (alliances, vassalages, unions)
    feats.sort(key=lambda ft: (ft['properties']['Name'], ft['properties']['FromYear'], ft['properties']['ToYear']))
    corrections = apply_corrections(feats)
    rows = []
    for k, ft in enumerate(feats, start=1):
        p = ft['properties']
        lon, lat = label_point(ft['geometry'])
        to = p['ToYear']
        eras = [era_id(i) for i, (s, e) in enumerate(ERAS) if p['FromYear'] <= e and (to >= s or to >= PRESENT_FROM)]
        rows.append({'k': k, 'name': p['Name'], 'type': p['Type'], 'from': p['FromYear'], 'to': to,
                     'area_km2': round(p['Area']),             # Cliopatria's Area is in km²
                     'wikidata': p['Wikidata'] or '', 'label_lon': lon, 'label_lat': lat, 'eras': ';'.join(eras)})
        ft['properties'] = {'k': k}
    # 1. simplify once over all shapes, so a shape looks the same in every era file
    src = os.path.join(tmp, 'all.json')
    with open(src, 'w', encoding='utf-8') as f:
        json.dump({'type': 'FeatureCollection', 'features': feats}, f)
    simp = os.path.join(tmp, 'simp.json')
    # no -clean (S527, D9 a): cleaning one layer of 13,797 overlapping shapes rebuilt rings along other polities' borders
    # (Republic of China 1914 at 17.6 M km² over Tibet, Nepal and north India; Spain 1914 into France; 301 shapes inflated)
    run([a.mapshaper, '-i', src, '-simplify', a.keep, 'weighted', 'keep-shapes',
         '-o', simp, 'precision=0.001', 'format=geojson'])
    with open(simp, encoding='utf-8') as f:
        sfeats = {ft['properties']['k']: ft for ft in json.load(f)['features'] if ft.get('geometry')}
    check_areas(rows, sfeats, 'simplified')
    lost = [r['k'] for r in rows if r['k'] not in sfeats]
    if lost:
        print(f'warning: {len(lost)} shapes lost in simplification: {lost[:10]}')
    # 1a. base map (first since S530: the coast fit reads its land)
    layers = []
    for name, fn, rank in (('land', 'ne_50m_land', None), ('lakes', 'ne_50m_lakes', LAKE_MAX_RANK),
                           ('rivers', 'ne_50m_rivers_lake_centerlines', RIVER_MAX_RANK)):
        with open(os.path.join(a.ne, fn + '.geojson'), encoding='utf-8') as f:
            g = json.load(f)
        keep = [{'type': 'Feature', 'properties': {}, 'geometry': ft['geometry']} for ft in g['features']
                if ft.get('geometry') and (rank is None or (ft['properties'].get('scalerank') or 99) <= rank)]
        p = os.path.join(tmp, f'{name}.json')
        with open(p, 'w', encoding='utf-8') as f:
            json.dump({'type': 'FeatureCollection', 'features': keep}, f)
        layers.append(p)
    base = os.path.join(out, 'base.json')
    run([a.mapshaper, '-i', *layers, 'combine-files', '-simplify', '20%', 'keep-shapes', '-o', base,
         'format=topojson', 'quantization=100000'])
    # 1b. fit to the base map's coast (S530): POLITY shapes only; RELATION shapes (alliances, unions) stay as simplified
    import coastfit
    from shapely.geometry import shape as _shape
    land = coastfit.Land(base)
    pol = {r['k']: _shape(sfeats[r['k']]['geometry']) for r in rows if r['type'] == 'POLITY' and r['k'] in sfeats}
    pol = {k: (g if g.is_valid else g.buffer(0)) for k, g in pol.items()}
    meta = {r['k']: (r['name'], r['from'], r['to'] if r['to'] < PRESENT_FROM else 9999) for r in rows}
    fitted = coastfit.fit_many(pol, meta, land)
    for k, geom in fitted.items():
        if geom is not None:                    # a shape the fit would empty (none in v0.2.1) stays as simplified
            sfeats[k]['geometry'] = geom
    print(f'coast fit: {len(fitted)} shapes, {sum(1 for v in fitted.values() if v is None)} kept as simplified (empty after the fit)')
    check_areas(rows, sfeats, 'fitted', limit=FIT_MAX)
    # 2. one TopoJSON per era
    era_tab = []
    for i, (s, e) in enumerate(ERAS):
        eid = era_id(i)
        fc = [{'type': 'Feature', 'properties': {'k': r['k']}, 'geometry': sfeats[r['k']]['geometry']}
              for r in rows if eid in r['eras'].split(';') and r['k'] in sfeats]
        ein = os.path.join(tmp, f'{eid}.json')
        with open(ein, 'w', encoding='utf-8') as f:
            json.dump({'type': 'FeatureCollection', 'features': fc}, f)
        eout = os.path.join(out, 'eras', f'{eid}.json')
        run([a.mapshaper, '-i', ein, '-o', eout, 'format=topojson', 'quantization=100000', 'id-field=k'])
        # mapshaper names the object after the input file; rename it to "shapes"
        with open(eout, encoding='utf-8') as f:
            topo = json.load(f)
        obj = topo['objects'].pop(next(iter(topo['objects'])))
        for g in obj.get('geometries', []):
            g['id'] = g.get('id', g.get('properties', {}).get('k'))
            g.pop('properties', None)
        topo['objects'] = {'shapes': obj}
        with open(eout, 'w', encoding='utf-8', newline='\n') as f:
            json.dump(topo, f, separators=(',', ':'))
        check_areas(rows, topo_features(topo), eid, limit=FIT_MAX)   # the same check on the shapes as the site will decode them
        era_tab.append({'id': eid, 'from': s, 'to': e, 'file': f'eras/{eid}.json', 'shapes': len(fc),
                        'bytes': os.path.getsize(eout)})
        print(f'{eid} {s}..{e}: {len(fc)} shapes, {os.path.getsize(eout) / 1e6:.2f} MB')
    # 4. manifest and shape list
    with open(os.path.join(out, 'shapes.csv'), 'w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator='\n')
        w.writeheader()
        w.writerows(rows)
    man = {'cliopatria_release': RELEASE, 'present_from': PRESENT_FROM, 'credit_en': CREDIT_EN, 'credit_zh': CREDIT_ZH,
           'simplify': f'mapshaper -simplify {a.keep} weighted keep-shapes (no -clean, S527); quantization 1e5; area check <= {INFLATE_MAX}x',
           'coast_fit': f'S530: POLITY shapes clipped to the base map land and grown by up to {coastfit.REACH} deg into bare coastal land '
                        f'(strip {coastfit.STRIP} deg) that no contemporary shape covers (scripts/coastfit.py); area check <= {FIT_MAX}x',
           'corrections': corrections,
           'basemap': 'Natural Earth 1:50m land, lakes (scalerank <= %d), rivers (scalerank <= %d)' % (LAKE_MAX_RANK, RIVER_MAX_RANK),
           'shapes': len(rows), 'eras': era_tab, 'base_bytes': os.path.getsize(base)}
    with open(os.path.join(out, 'manifest.json'), 'w', encoding='utf-8', newline='\n') as f:
        json.dump(man, f, ensure_ascii=False, indent=1)
    print(f'{len(rows)} shapes; base {os.path.getsize(base) / 1e6:.2f} MB; total eras '
          f'{sum(e["bytes"] for e in era_tab) / 1e6:.1f} MB')


if __name__ == '__main__':
    main()
