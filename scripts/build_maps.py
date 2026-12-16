"""Stage 5b (S524): build the static map geometry in geo/ from Cliopatria and Natural Earth.

Run from the repo root, only when the Cliopatria release or the simplification changes (not after ordinary data edits:
the per-polity-year resolver runs in build.py and reads only the files written here):

    python scripts/build_maps.py --clio PATH/cliopatria.geojson --ne DIR_WITH_NATURAL_EARTH_GEOJSON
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

RELEASE = 'v0.2.2'
CREDIT_EN = 'Territories: Cliopatria v0.2.2 (Seshat Global History Databank), CC BY 4.0; base map: Natural Earth (public domain)'
CREDIT_ZH = '疆域：Cliopatria v0.2.2（Seshat全球历史数据库），CC BY 4.0；底图：Natural Earth（公有领域）'
PRESENT_FROM = 2024          # Cliopatria's last year: a shape ending in 2024 stands for the present (S523)
# Eras: chosen so each file stays under about 2 MB, 0.45 MB gzipped (GitHub Pages serves gzip)
ERAS = [(-3400, -1001), (-1000, -501), (-500, -1), (1, 499), (500, 699), (700, 899), (900, 1149), (1150, 1349), (1350, 1499),
        (1500, 1649), (1650, 1779), (1780, 1859), (1860, 1913), (1914, 1945), (1946, 2026)]
# S530: corrections to Cliopatria's geometry, applied before anything else, in list order (the shape's area is scaled
# to match). (name, from, to, action, box lon0 lat0 lon1 lat1 | year | line, reason[, (other name, from, to)]):
#   'drop'  removes the parts whose label point lies in the box;
#   'move'  also adds them to the other shape (S530 D4 b);
#   'split' (S531) cuts the shape at the year into two rows, from-(year-1) and year-to, with the same geometry, so a later
#           entry can change one of them (geo/shapes.csv then has one row more);
#   'copy'  (S531) gives the shape the other shape's geometry and area (a snapshot Cliopatria filled with the wrong place);
#   'add'   (S531) joins the other shape's geometry to this one;
#   'cut'   (S537) splits the shape along a hand-drawn line (lon, lat points): the pieces on the side of the line given
#           by the closing points stay, the others become a new shape (other name, same years; geo/shapes.csv one row more);
#   'rename' (S537) gives the whole shape the other name;
#   'transfer' (S537) gives the land inside a hand-drawn polygon (lon, lat points) to the other shape;
#   'extract' (S537) adds a new shape (other name, years): this shape's land inside the given shapes (and boxes).
# Each was checked against history and the neighbouring snapshots (S530 report section 2, S531 report section 3); S537
# re-keyed them to Cliopatria v0.2.2 (of the 30: 12 dropped as fixed by the release, 9 kept, 9 re-keyed to v0.2.2's years) and
# added the Northern Wei transfer and the Volhynia drop (capital-in-territory scan), the Abkhazia/Iberia cut (S536 D2 a),
# the kingdoms inside the Kalmar and Jagiellonian unions (D9-D10) and the Vakataka cut (D11).
# S537: the border between the Kingdom of the Iberians (Tao-Klarjeti) and the Kingdom of Abkhazia ("Georgia") of
# Cliopatria v0.2.1, which v0.2.2 merged into one "Kingdom of the Iberians" 888-1009; drawn by hand along v0.2.1's
# border (6 points) and extended 0.15 degrees past both ends. Pieces south of it stay Iberian.
IBERIA_LINE = ((43.7265, 41.1079), (43.5785, 41.1328), (43.1926, 41.1977), (42.8633, 41.5869), (42.6244, 41.5869),
               (42.4426, 41.4571), (41.5783, 41.522), (41.4287, 41.5332))
IBERIA_CUT = (IBERIA_LINE, ((41.4287, 39.5), (43.7265, 39.5)))
_IBERIA_WHY = ('v0.2.2 merged the Kingdom of Abkhazia ("Georgia" in v0.2.1, 888-1009) into the Kingdom of the Iberians; '
               'cut along v0.2.1\'s border: Tao-Klarjeti stays Iberian, the rest is Abkhazia again (S536 D2 a)')
KALMAR = ((1402, 1406), (1407, 1414), (1415, 1421), (1422, 1428), (1429, 1449), (1450, 1452), (1453, 1458), (1459, 1467),
          (1468, 1474), (1475, 1481), (1482, 1501), (1502, 1520), (1521, 1525))
JAGIELLON = ((1450, 1452), (1453, 1458), (1459, 1462), (1463, 1467), (1468, 1474), (1475, 1481), (1482, 1491), (1492, 1496),
             (1497, 1501), (1502, 1506), (1507, 1511), (1512, 1515), (1516, 1518), (1519, 1525), (1526, 1539), (1540, 1546),
             (1547, 1555), (1556, 1563), (1564, 1571))
NORWAY, DENMARK, SWEDEN = ('Old Kingdom of Norway', 1395, 1401), ('Kingdom of Denmark', 1395, 1401), ('Kingdom of Sweden', 1395, 1401)
POLAND, LITHUANIA = ('Kingdom of Poland', 1440, 1449), ('Grand Duchy of Lithuania', 1431, 1449)
ROYAL_PRUSSIA = (14.0, 53.0, 20.5, 55.0)
_UNION_WHY = ("the kingdom drawn only inside its union's shape; its part inside its own last separate snapshot "
              '(S537 D9-D10)')
VAKATAKA_CUT = (((77.5, 30.0), (77.5, 10.0)), ((90.0, 10.0), (90.0, 30.0)))
_VAKATAKA_WHY = ('the Vatsagulma branch (west of 77.5 E) cut from the realm the senior branch draws; a straight line, low '
                 'confidence (S537 D11)')
NWEI_BOX = ((110.5, 37.0), (118.5, 37.0), (118.5, 41.3), (110.5, 41.3))
_NWEI_WHY = ('Pingcheng (Datong), the Northern Wei capital 398-493, and the land south of the Yinshan drawn as Rouran; '
             'Northern Wei held them to its end (S537, capital-in-territory scan)')
CORRECTIONS = [
    ('Republic of China', 1950, 1952, 'move', (108.0, 17.5, 111.5, 20.5),
     'Hainan: taken by the PRC in April-May 1950, yet kept in the Republic of China 1950-52 and missing from the PRC '
     '1950-52 shape (v0.2.2 fixed 1953-; S537 re-keyed)',
     ("People's Republic of China", 1950, 1952)),
    # S531 (cross-check, D1 a, D2 a, D5 a); still needed in v0.2.2 (S537)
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
    ('Gran Colombia', 1824, 1824, 'drop', (-70.0, -23.5, -57.0, -9.5),
     'Upper Peru (royalist to 1825; Bolivia independent from August 1825) drawn inside Gran Colombia; v0.2.2 fixed '
     '1825- (S537 re-keyed)'),
    ('Republic of Sudan', 1996, 2013, 'split', 2012, 'South Sudan became independent on 9 July 2011 (S537 re-keyed)'),
    ('Republic of Sudan', 2012, 2013, 'copy', None,
     "South Sudan kept inside Sudan to 2013 (Cliopatria's South Sudan starts in 2014); Sudan's 2014 shape is used",
     ('Republic of Sudan', 2014, 2023)),
    ('Republic of Indonesia', 1950, 1952, 'drop', (135.0, -9.5, 141.5, -0.5),
     'West New Guinea was Dutch until October 1962 (UN administration to May 1963); Cliopatria has no shape for it, so it '
     'is left bare'),
    ('Republic of Indonesia', 1953, 1959, 'drop', (135.0, -9.5, 141.5, -0.5), 'West New Guinea Dutch until 1962'),
    ('Republic of Indonesia', 1960, 1975, 'split', 1963, 'West New Guinea under Indonesia from May 1963'),
    ('Republic of Indonesia', 1960, 1962, 'drop', (135.0, -9.5, 141.5, -0.5), 'West New Guinea Dutch until 1962'),
    ('Chola Empire', 1056, 1071, 'split', 1070, 'Vijayabahu I took Polonnaruwa from the Cholas in 1070 (S537 re-keyed: '
     'v0.2.2 fixed 1072-)'),
    ('Chola Empire', 1070, 1071, 'drop', (79.4, 5.8, 82.0, 10.0), 'northern Sri Lanka kept by the Cholas after 1070'),
    ('Kingdom of Sardinia', 1800, 1802, 'drop', (6.5, 43.7, 9.3, 46.5),
     "Piedmont: French from June 1800, annexed 1802; the House of Savoy kept only the island (v0.2.2 fixed 1803-; S537 "
     're-keyed)'),
    ('Commonwealth of Australia', 1946, 1975, 'move', (154.0, -7.0, 156.5, -4.5),
     'Bougainville and Buka (Territory of New Guinea) drawn inside Australia; v0.2.2 fixed 1976- and has a "Territory of '
     'Papua and New Guinea" 1946-75 without them (S537 re-keyed)', ('Territory of Papua and New Guinea', 1946, 1975)),
    ('Hunnic Empire', 397, 401, 'drop', (37.0, 36.0, 47.0, 41.5),
     'Armenia held after the raid of 395-96, which left no rule there (medium confidence; v0.2.2 names the shape '
     '"Hunnic Empire", 397-401 only; S537 re-keyed)'),
    # S537 (S534 D8: capital-in-territory scan). Northern Wei: v0.2.2 (as v0.2.1) draws the Rouran Khaganate south to the
    # Great Wall from 402, over Pingcheng (Datong), Northern Wei's capital to 493, and northern Shanxi and Hebei, which
    # Northern Wei held to its end (the Six Garrisons stood north of them). The Rouran land south of 41.3 N, east of 110.5 E
    # goes to Northern Wei (the Rouran shapes split where Northern Wei's snapshots change: 451, 510).
    ('Rouran Khaganate', 441, 475, 'split', 451, 'to match the Northern Wei snapshots (451)'),
    ('Rouran Khaganate', 480, 533, 'split', 510, 'to match the Northern Wei snapshots (510)'),
    *[('Rouran Khaganate', a, b, 'transfer', NWEI_BOX, _NWEI_WHY, ('Northern Wei', c, d))
      for a, b, c, d in ((402, 406, 402, 409), (407, 409, 402, 409), (410, 413, 410, 413), (414, 416, 414, 416),
                         (417, 425, 417, 425), (426, 438, 426, 438), (439, 440, 439, 440), (441, 450, 441, 450),
                         (451, 475, 451, 475), (476, 479, 476, 479), (480, 509, 480, 509), (510, 533, 510, 533))],
    # S537: v0.2.2's Principality of Volhynia 1056-1191 carries the Pontic steppe and a piece of Crimea (to 532 thousand
    # km^2; v0.2.1: Volhynia alone, 82 thousand); only the Volhynian part (north of 50.3 N) is kept
    *[('Principality of Volhynia', a, b, 'drop', (22.0, 43.0, 39.5, 50.3),
       "the Pontic steppe and Crimea drawn inside Volhynia in v0.2.2 (v0.2.1 and v0.2.2's 1192- shape: Volhynia alone)")
      for a, b in ((1056, 1065), (1066, 1093), (1094, 1187), (1188, 1191))],
    # S537 D9-D10: kingdoms inside a union's shape. Cliopatria v0.2.2 draws Norway, Denmark and Sweden only as the Kalmar
    # Union from 1402 (and Norway as Denmark-Norway from 1526), Poland and Lithuania only as "House of Jagiellon" from
    # 1450; each kingdom gets the part of the union's shape inside its own last separate shape (Poland also Royal
    # Prussia, from 1466). The new shapes take the kingdoms' Cliopatria names, so their crosswalk rows draw them.
    *[('(Kalmar Union)', a, b, 'extract', {'shapes': [t]}, _UNION_WHY, (t[0], a, b))
      for a, b in KALMAR for t in (NORWAY, DENMARK) + ((SWEDEN,) if not (1502 <= a <= 1520) else ())],
    *[('Denmark-Norway', a, b, 'extract', {'shapes': [NORWAY]}, _UNION_WHY, (NORWAY[0], a, b)) for a, b in ((1526, 1539),)],
    *[('House of Jagiellon', a, b, 'extract', {'shapes': [t], 'boxes': bxs}, _UNION_WHY, (t[0], a, b))
      for a, b in JAGIELLON for t, bxs in ((POLAND, [ROYAL_PRUSSIA]), (LITHUANIA, []))],
    # S537 D11: the Vakataka realm 330-480 cut along 77.5 E (low confidence): the Vatsagulma branch west (Washim, Ajanta,
    # to the Godavari), the senior Nandivardhana branch east (Nagpur, Wardha); the cut-off shapes are named
    # "Vakataka Kingdom (Vatsagulma)"
    ('Vakataka Kingdom', 306, 346, 'split', 330, 'the partition of c. 330'),
    ('Vakataka Kingdom', 476, 489, 'split', 481, 'the senior branch ends c. 480'),
    *[('Vakataka Kingdom', a, b, 'cut', VAKATAKA_CUT, _VAKATAKA_WHY, ('Vakataka Kingdom (Vatsagulma)', a, b))
      for a, b in ((330, 346), (347, 352), (353, 409), (410, 450), (451, 475), (476, 480))],
    # S537 (S536 D2 a)
    ('Kingdom of the Iberians', 888, 910, 'cut', IBERIA_CUT, _IBERIA_WHY, ('Georgia', 888, 910)),
    ('Kingdom of the Iberians', 911, 946, 'cut', IBERIA_CUT, _IBERIA_WHY, ('Georgia', 911, 946)),
    ('Kingdom of the Iberians', 947, 959, 'cut', IBERIA_CUT, _IBERIA_WHY, ('Georgia', 947, 959)),
    ('Kingdom of the Iberians', 960, 979, 'cut', IBERIA_CUT, _IBERIA_WHY, ('Georgia', 960, 979)),
    ('Kingdom of the Iberians', 980, 999, 'cut', IBERIA_CUT, _IBERIA_WHY, ('Georgia', 980, 999)),
    ('Kingdom of the Iberians', 1000, 1009, 'rename', None,
     'the 1000-09 snapshot is the Abkhazian kingdom only (v0.2.1 "Georgia" 980-1009; Tao-Klarjeti not drawn), as in v0.2.1 '
     '(S536 D2 a)', ('Georgia', 1000, 1009)),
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


# S537 (S534 D8 a): island retention. mapshaper's keep-shapes keeps one ring per shape, so the 4 % simplification dropped
# whole islands of multi-part shapes (the United States kept Hawai'i but lost O'ahu, Maui and Kaua'i). Parts of at least
# ISLAND_MIN_KM2 that the simplified shape lost (or kept less than 70 % of) are put back, simplified by ISLAND_TOL
# degrees (about 1 km).
ISLAND_MIN_KM2 = 150
ISLAND_TOL = 0.01
# ... and checked after the coast fit: every shape whose Cliopatria geometry holds one of these points must still hold it
ISLAND_TESTS = [('Honolulu (Oahu)', -157.86, 21.31), ('Kahului (Maui)', -156.47, 20.89), ('Lihue (Kauai)', -159.37, 21.98),
                ('Valletta (Malta)', 14.45, 35.88), ('Manama (Bahrain)', 50.55, 26.21), ('Singapore', 103.82, 1.35),
                ('Port Louis (Mauritius)', 57.50, -20.16), ('Zanzibar', 39.20, -6.16), ('Bridgetown (Barbados)', -59.60, 13.10),
                ('Nuku\'alofa (Tonga)', -175.20, -21.14), ('Male (Maldives)', 73.51, 4.18), ('Victoria (Mahe)', 55.45, -4.62),
                ('Apia (Upolu)', -171.76, -13.83), ('Hamilton (Bermuda)', -64.78, 32.29), ('Saint Helena', -5.72, -15.95),
                ('Rhodes', 28.22, 36.43), ('Corfu', 19.92, 39.62), ('Ibiza', 1.43, 38.91), ('Gotland (Visby)', 18.30, 57.64),
                ('Okinawa (Naha)', 127.68, 26.21), ('Jeju', 126.53, 33.50), ('Penang', 100.33, 5.41), ('Bali (Denpasar)', 115.22, -8.65),
                ('Martinique', -61.02, 14.64), ('Guadeloupe', -61.55, 16.24), ('Trinidad', -61.35, 10.45), ('Reunion', 55.45, -20.88)]


def restore_islands(feats, sfeats, land):
    """S537: put back (1) the parts of at least ISLAND_MIN_KM2 that simplification dropped, or kept less than 70 % of, and
    (2) the base map's islands that Cliopatria's shape holds at least half of but the simplified shape less than half of
    what Cliopatria holds (islands that Cliopatria draws joined to the mainland, e.g. Singapore with Malaya)."""
    from shapely import set_precision
    from shapely.geometry import shape, mapping
    from shapely.ops import unary_union
    from shapely.prepared import prep
    added = part = isl = shapes = 0
    for ft in feats:
        k = ft['properties']['k']
        if k not in sfeats:
            continue
        g0 = ft['geometry']
        sg = shape(sfeats[k]['geometry'])
        sg = sg if sg.is_valid else sg.buffer(0)
        back = []
        if g0['type'] == 'MultiPolygon':
            big = [p for p in g0['coordinates'] if ring_area_km2({'type': 'Polygon', 'coordinates': p}) >= ISLAND_MIN_KM2]
            if len(big) >= 2:
                ps = prep(sg)
                for p in big:
                    P = shape({'type': 'Polygon', 'coordinates': p})
                    P = P if P.is_valid else P.buffer(0)
                    if not ps.intersects(P):
                        back.append(P); added += 1
                    elif not ps.contains(P) and sg.intersection(P).area < 0.7 * P.area:
                        back.append(P); part += 1
        G = shape(g0)
        G = G if G.is_valid else G.buffer(0)
        sg2 = unary_union([sg, *back]) if back else sg
        for i in land.itree.query(G):
            I = land.islands[i]
            c0 = G.intersection(I).area
            if c0 >= 0.5 * I.area and sg2.intersection(I).area < 0.5 * c0:
                back.append(G.intersection(I.buffer(0.05))); isl += 1
        if back:
            back = [b.simplify(ISLAND_TOL, preserve_topology=True) for b in back]
            # on mapshaper's 0.001-degree grid (precision=0.001), so that no near-coincident edges trouble GEOS later
            u = set_precision(unary_union([sg, *back]), 0.001)
            sfeats[k]['geometry'] = json.loads(json.dumps(mapping(u)))
            shapes += 1
    print(f'island retention: {added} lost and {part} shrunken parts of >= {ISLAND_MIN_KM2} km2, {isl} base-map islands '
          f'put back in {shapes} shapes')
    return added + part + isl


def restore_base_islands(simplified, original):
    """S537: the base map's 20 % simplification shrank 572 Natural Earth islands of over 100 km² (28 of them to slivers:
    Okinawa, Abaco, Lifou, Mainland Orkney …), so the coast fit had little or no land for them; every island that kept
    less than 70 % of its area is put back, simplified by ISLAND_TOL degrees."""
    from shapely.geometry import shape, mapping
    from shapely.ops import unary_union
    import coastfit
    with open(simplified, encoding='utf-8') as f:
        sl = json.load(f)
    with open(original, encoding='utf-8') as f:
        ol = json.load(f)
    geoms = sl['geometries'] if 'geometries' in sl else [ft['geometry'] for ft in sl['features'] if ft.get('geometry')]
    S = unary_union([shape(g).buffer(0) for g in geoms])
    back = []
    for ft in ol['features']:
        for p in coastfit.polys(shape(ft['geometry'])):
            if ring_area_km2(mapping(p)) >= 100 and S.intersection(p).area < 0.7 * p.area:
                back.append(p.simplify(ISLAND_TOL, preserve_topology=True))
    sl = {'type': 'GeometryCollection', 'geometries': geoms + [json.loads(json.dumps(mapping(b))) for b in back]}
    with open(simplified, 'w', encoding='utf-8') as f:
        json.dump(sl, f)
    print(f'base map: {len(back)} islands of >= 100 km2 put back')


def check_islands(feats, sfeats, rows, land):
    """S537: every shape whose Cliopatria geometry holds a test point must still hold that island after the fit: at least
    half of what Cliopatria holds of the base map's island nearest the point (within 0.3 degrees), or the point itself
    (within 5 km) where the base map has no island there."""
    from shapely.geometry import shape, Point
    from shapely.prepared import prep
    isl = {}
    for label, lon, lat in ISLAND_TESTS:
        pt = Point(lon, lat)
        near = [I for I in (land.islands[i] for i in land.itree.query(pt.buffer(0.3))) if I.distance(pt) <= 0.3]
        isl[label] = min(near, key=lambda I: I.distance(pt)) if near else None
    name = {r['k']: (r['name'], r['from'], r['to']) for r in rows}
    tests = [(label, Point(lon, lat)) for label, lon, lat in ISLAND_TESTS]
    lost, n = [], 0
    for ft in feats:
        k = ft['properties']['k']
        if k not in sfeats:
            continue
        g0 = shape(ft['geometry'])
        g0 = prep(g0 if g0.is_valid else g0.buffer(0))
        g1 = None
        for label, pt in tests:
            if not g0.contains(pt):
                continue
            n += 1
            g1 = g1 or shape(sfeats[k]['geometry'])
            I = isl[label]
            if I is not None:
                g0f = shape(ft['geometry'])
                g0f = g0f if g0f.is_valid else g0f.buffer(0)
                ok = g1.intersection(I).area >= 0.5 * g0f.intersection(I).area
            else:
                ok = g1.distance(pt) <= 0.05
            if not ok:
                lost.append((label, *name[k]))
    print(f'island check: {n} shape-island pairs, {len(lost)} lost')
    if lost:
        sys.exit('islands lost:\n' + '\n'.join(map(str, lost[:40])))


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
        if act == 'extract':                                # S537: a kingdom's land inside its union's shape
            from shapely.geometry import box as _box
            tmpl = [one(*t) for t in bx['shapes']]
            T = unary_union([shape(t['geometry']) if shape(t['geometry']).is_valid else shape(t['geometry']).buffer(0)
                             for t in tmpl] + [_box(*b) for b in bx.get('boxes', ())])
            g = shape(ft['geometry']); g = g if g.is_valid else g.buffer(0)
            parts = [q for q in getattr(g.intersection(T), 'geoms', [g.intersection(T)])
                     if q.geom_type in ('Polygon', 'MultiPolygon') and not q.is_empty]
            if not parts:
                sys.exit(f'correction: nothing to extract from {name} {f0}-{t0}')
            geom = json.loads(json.dumps(mapping(unary_union(parts))))
            area = ft['properties']['Area'] * ring_area_km2(geom) / ring_area_km2(ft['geometry'])
            nm, nf, nt = dest[0]
            same = [x for x in feats if x['properties']['Name'] == nm and x['properties']['FromYear'] <= nt
                    and x['properties']['ToYear'] >= nf]
            if same and not (len(same) == 1 and (same[0]['properties']['FromYear'], same[0]['properties']['ToYear'])
                             == (nf, nt) and same[0]['properties']['Area'] < 1000):
                sys.exit(f'correction: {nm} already has a shape in {nf}-{nt}')
            if same:                                        # a fragment of under 1,000 km2 (Denmark 1402-06): replaced
                same[0]['geometry'] = geom; same[0]['properties']['Area'] = area
            else:
                new = _copy.deepcopy(ft)
                tw = tmpl[0]['properties']
                new['geometry'] = geom
                new['properties'].update(Name=nm, FromYear=nf, ToYear=nt, Area=area, Wikidata=tw.get('Wikidata', ''),
                                         Wikipedia=tw.get('Wikipedia', ''))
                feats.append(new)
            done.append({'name': name, 'from': f0, 'to': t0, 'action': act, 'new_shape': [nm, nf, nt],
                         'templates': [list(t) for t in bx['shapes']], 'boxes': [list(b) for b in bx.get('boxes', ())],
                         'new_area_km2': round(area), 'reason': why})
            print(f'correction: {nm} {nf}-{nt} extracted from {name}: {round(area)} km2')
            continue
        if act == 'transfer':                               # S537: the land inside a hand-drawn polygon goes to the other shape
            from shapely.geometry import Polygon
            P = Polygon(bx)
            g = shape(ft['geometry']); g = g if g.is_valid else g.buffer(0)
            moved = g.intersection(P)
            if moved.is_empty or moved.area < 1e-3:
                sys.exit(f'correction: nothing to transfer in {name} {f0}-{t0}')
            tf = one(*dest[0]); tg = shape(tf['geometry']); tg = tg if tg.is_valid else tg.buffer(0)
            again = any(x.get('transferred_to') == list(dest[0]) for x in done)   # a second source year into the same shape
            if not again and tg.intersection(moved).area > 0.05 * moved.area:
                sys.exit(f'correction: {dest[0]} already holds much of what would be transferred')
            old_a, t_old = ring_area_km2(ft['geometry']), ring_area_km2(tf['geometry'])
            ft['geometry'] = json.loads(json.dumps(mapping(g.difference(P))))
            tf['geometry'] = json.loads(json.dumps(mapping(unary_union([tg, moved]))))
            ratio, tr = ring_area_km2(ft['geometry']) / old_a, ring_area_km2(tf['geometry']) / t_old
            ft['properties']['Area'] *= ratio; tf['properties']['Area'] *= tr
            done.append({'name': name, 'from': f0, 'to': t0, 'action': act, 'polygon': [list(p) for p in bx],
                         'transferred_to': list(dest[0]), 'area_km2_after': round(ft['properties']['Area']), 'reason': why})
            print(f'correction: {name} {f0}-{t0}: area x{ratio:.3f}; {dest[0]} area x{tr:.3f}')
            continue
        if act == 'rename':                                 # S537
            if any(x['properties']['Name'] == dest[0][0] and x['properties']['FromYear'] <= t0
                   and x['properties']['ToYear'] >= f0 for x in feats):
                sys.exit(f'correction: {dest[0][0]} already has a shape in {f0}-{t0}')
            ft['properties']['Name'] = dest[0][0]
            done.append({'name': name, 'from': f0, 'to': t0, 'action': act, 'renamed_to': dest[0][0], 'reason': why})
            print(f'correction: {name} {f0}-{t0} renamed {dest[0][0]}')
            continue
        if act == 'cut':                                    # S537: split along a hand-drawn line
            from shapely.geometry import LineString, Polygon
            from shapely.ops import split as _split
            line, closing = bx
            L = LineString(line); keep_side = Polygon(list(line) + list(closing))
            if any(x['properties']['Name'] == dest[0][0] and x['properties']['FromYear'] <= t0
                   and x['properties']['ToYear'] >= f0 for x in feats):
                sys.exit(f'correction: {dest[0][0]} already has a shape in {f0}-{t0}')
            g = shape(ft['geometry']); g = g if g.is_valid else g.buffer(0)
            pieces = []
            for part in getattr(g, 'geoms', [g]):
                pieces += list(_split(part, L).geoms) if part.intersects(L) else [part]
            keep = [q for q in pieces if keep_side.contains(q.representative_point())]
            rest = [q for q in pieces if not keep_side.contains(q.representative_point())]
            if not keep or not rest:
                sys.exit(f'correction: the cut of {name} {f0}-{t0} leaves one side empty')
            old_a, area = ring_area_km2(ft['geometry']), ft['properties']['Area']
            new = _copy.deepcopy(ft)
            ft['geometry'] = json.loads(json.dumps(mapping(unary_union(keep))))
            new['geometry'] = json.loads(json.dumps(mapping(unary_union(rest))))
            ft['properties']['Area'] = area * ring_area_km2(ft['geometry']) / old_a
            twin = next((x['properties'] for x in feats if x['properties']['Name'] == dest[0][0]), {})
            new['properties'].update(Name=dest[0][0], Area=area * ring_area_km2(new['geometry']) / old_a,
                                     Wikidata=twin.get('Wikidata', ''), Wikipedia=twin.get('Wikipedia', ''))
            feats.append(new)
            done.append({'name': name, 'from': f0, 'to': t0, 'action': act, 'line': [list(p) for p in line],
                         'new_shape': dest[0][0], 'area_km2_after': round(ft['properties']['Area']),
                         'new_area_km2': round(new['properties']['Area']), 'reason': why})
            print(f'correction: {name} {f0}-{t0} cut: {round(ft["properties"]["Area"])} km2 kept, '
                  f'{round(new["properties"]["Area"])} km2 to {dest[0][0]}')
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
    sdir = os.path.join(tmp, 'base_s')
    os.makedirs(sdir, exist_ok=True)
    run([a.mapshaper, '-i', *layers, 'combine-files', '-simplify', '20%', 'keep-shapes', '-o', sdir + os.sep,
         'format=geojson', 'precision=0.0001'])
    restore_base_islands(os.path.join(sdir, 'land.json'), layers[0])        # S537
    run([a.mapshaper, '-i', *[os.path.join(sdir, n + '.json') for n in ('land', 'lakes', 'rivers')], 'combine-files',
         '-o', base, 'format=topojson', 'quantization=100000'])
    # 1b. fit to the base map's coast (S530): POLITY shapes only; RELATION shapes (alliances, unions) stay as simplified
    import coastfit
    from shapely.geometry import shape as _shape
    land = coastfit.Land(base)
    restore_islands(feats, sfeats, land)                # S537 (S534 D8 a)
    check_areas(rows, sfeats, 'islands put back')
    pol = {r['k']: _shape(sfeats[r['k']]['geometry']) for r in rows if r['type'] == 'POLITY' and r['k'] in sfeats}
    pol = {k: (g if g.is_valid else g.buffer(0)) for k, g in pol.items()}
    meta = {r['k']: (r['name'], r['from'], r['to'] if r['to'] < PRESENT_FROM else 9999) for r in rows}
    fitted = coastfit.fit_many(pol, meta, land)
    for k, geom in fitted.items():
        if geom is not None:                    # a shape the fit would empty (none in v0.2.1) stays as simplified
            sfeats[k]['geometry'] = geom
    print(f'coast fit: {len(fitted)} shapes, {sum(1 for v in fitted.values() if v is None)} kept as simplified (empty after the fit)')
    check_areas(rows, sfeats, 'fitted', limit=FIT_MAX)
    check_islands(feats, sfeats, rows, land)            # S537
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
           'simplify': f'mapshaper -simplify {a.keep} weighted keep-shapes (no -clean, S527); quantization 1e5; area check <= {INFLATE_MAX}x; '
                       f'islands of >= {ISLAND_MIN_KM2} km2 dropped by the simplification put back (S537)',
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
