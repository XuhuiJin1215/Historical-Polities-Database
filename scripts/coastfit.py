"""Stage 5h (S530): fit the simplified territories to the base map's coastline.

Cliopatria's shapes are drawn at a coarser scale than the Natural Earth coast of the base map (Great Britain and Ireland
1913 have 420 points in all), so on the map a territory spilt into the sea in one place and left the land bare in another
(Cornwall, south Taiwan). fit() turns each simplified shape into

    (shape ∩ land)  ∪  (bare coastal land within REACH of it that no contemporary Cliopatria shape covers)
                    ∪  (the rest of any island it holds at least half of, where no contemporary shape lies)

so the sea overhang is cut off along the base map's own coast and bare coastal land next to the shape is filled. Inland
borders are untouched (only land within STRIP of the sea is ever added), and a part with little land under it (an island that
Natural Earth 1:50m lacks) is kept as it is. "Contemporary" = any other Cliopatria POLITY shape (not the same entity) whose
years overlap and that does not lie over more than OVERLAP of it (empire composites do not block). Areas in shapes.csv / pieces.csv stay those of the original geometry.

Used by build_maps.py (geo/eras/) and build_layers.py (geo/pieces/). Needs shapely.
"""
import json, multiprocessing as mp

REACH = 0.25        # degrees (about 25 km): how far a shape may grow into bare coastal land
STRIP = 0.35        # degrees: the coastal strip of land that may be filled
KEEP_ISLAND = 0.3   # a part with less than this share of its area on land is kept as it is
GRID = 5            # degrees: land is cut into tiles for speed
MIN_PART = 1e-4     # square degrees (about 1 km²): smaller parts left by the cut are dropped
ISLAND_MAX = 40     # square degrees: land polygons up to this size (Great Britain about 30) count as islands
ISLAND_SHARE = 0.5  # a shape holding at least half of an island takes the rest of it that no contemporary shape covers
                    # (simplification and Cliopatria's own coarse rings cut off capes: south Taiwan, Cornwall, Sicily's tips)
OVERLAP = 0.2      # a contemporary shape covering more than this share of the shape is an encompassing entity, not a neighbour
GROW_MAX = 0.25     # the added land may be at most this share of the shape's land; else REACH / 3 is tried, then nothing
                    # (thin coastal shapes such as trading posts and Phoenician colonies would otherwise double)


def decode_topo(path, obj):
    """Polygons of one object of a quantised TopoJSON file, as shapely geometries (in file order)."""
    from shapely.geometry import shape
    t = json.load(open(path, encoding='utf-8'))
    (sx, sy), (tx, ty) = t['transform']['scale'], t['transform']['translate']
    arcs = []
    for a in t['arcs']:
        x = y = 0; pts = []
        for dx, dy in a:
            x += dx; y += dy; pts.append((x * sx + tx, y * sy + ty))
        arcs.append(pts)
    def ring(ix):
        pts = []
        for i in ix:
            a = arcs[i] if i >= 0 else arcs[~i][::-1]
            pts += a if not pts else a[1:]
        return pts
    out = []
    for g in t['objects'][obj]['geometries']:
        if g['type'] == 'Polygon':
            out.append((g.get('id'), shape({'type': 'Polygon', 'coordinates': [ring(r) for r in g['arcs']]})))
        elif g['type'] == 'MultiPolygon':
            out.append((g.get('id'), shape({'type': 'MultiPolygon', 'coordinates': [[ring(r) for r in p] for p in g['arcs']]})))
    return out


class Land:
    def __init__(self, base_json):
        """The land of geo/base.json (the base map the site draws), in GRID-degree tiles, with its coastal strip."""
        from shapely.geometry import box
        from shapely.strtree import STRtree
        from shapely.ops import unary_union
        land = unary_union([g if g.is_valid else g.buffer(0) for _, g in decode_topo(base_json, 'land')])
        self.tiles, self.strips = [], []
        for x in range(-180, 180, GRID):
            for y in range(-90, 90, GRID):
                b = box(x, y, x + GRID, y + GRID)
                if not land.intersects(b):
                    continue
                t = land.intersection(b)
                if t.is_empty:
                    continue
                w = box(x, y, x + GRID, y + GRID).buffer(STRIP + 0.05, join_style=2)
                sea = w.difference(land.intersection(w))
                self.tiles.append(t)
                self.strips.append(t.intersection(sea.buffer(STRIP, 8)) if not sea.is_empty else None)
        self.tree = STRtree(self.tiles)
        self.islands = [p for p in polys(land) if p.area <= ISLAND_MAX]
        self.itree = STRtree(self.islands)

    def clip(self, g):
        from shapely.geometry import Polygon
        from shapely.ops import unary_union
        idx = sorted(self.tree.query(g))
        return unary_union([g.intersection(self.tiles[i]) for i in idx]) if idx else Polygon()

    def strip(self, g):
        from shapely.ops import unary_union
        parts = [g.intersection(self.strips[i]) for i in sorted(self.tree.query(g)) if self.strips[i] is not None]
        return unary_union(parts) if parts else None


def polys(g):
    if g is None or g.is_empty:
        return []
    if g.geom_type == 'Polygon':
        return [g]
    out = []
    for p in getattr(g, 'geoms', []):
        out += polys(p)
    return out


def fit(g, land, others=None, keep_islands=True):
    """g: a simplified shape (lon/lat); others: the union of the contemporary shapes near it, or None; keep_islands=False
    drops parts with little land under them instead of keeping them (pieces cut along Natural Earth's own countries)."""
    from shapely.ops import unary_union
    if g is None or g.is_empty:
        return g
    if not g.is_valid:
        g = g.buffer(0)
    keep, onland = [], []
    for p in polys(g):
        c = land.clip(p)
        if c.area < KEEP_ISLAND * p.area:
            if keep_islands:
                keep.append(p)
            elif not c.is_empty:
                onland.append(c)
        else:
            onland.append(c)
    core = unary_union(onland) if onland else None
    grow = None
    if core is not None and not core.is_empty:
        touch = core.buffer(1e-6)
        for reach in (REACH, REACH / 3):
            s = land.strip(core.buffer(reach, 8))
            if s is None or s.is_empty:
                break
            gr = s.difference(core)
            if others is not None and not others.is_empty:
                gr = gr.difference(others)
            gr = unary_union([p for p in polys(gr) if p.intersects(touch)]) if not gr.is_empty else None
            if gr is None or gr.is_empty or gr.area <= GROW_MAX * core.area:
                grow = gr
                break
    isl = []
    if core is not None and not core.is_empty:
        for i in sorted(land.itree.query(core)):
            I = land.islands[i]
            if core.intersection(I).area >= ISLAND_SHARE * I.area:
                rest = I.difference(core)
                if others is not None and not others.is_empty:
                    rest = rest.difference(others)
                if not rest.is_empty:
                    isl.append(rest)
    out = unary_union([x for x in [core, grow, *isl, *keep] if x is not None and not x.is_empty])
    return unary_union([p for p in polys(out) if p.area > MIN_PART])


# ---- many shapes at once (two processes; the result does not depend on their number) ----
_G = {}


def _work(k):
    from shapely.ops import unary_union
    L, geoms, meta, tree, keys = _G['land'], _G['geoms'], _G['meta'], _G['tree'], _G['keys']
    g = geoms[k]
    name, a, b = meta[k]
    near = [keys[i] for i in sorted(tree.query(g.buffer(REACH)))]
    oth = [geoms[j] for j in near if j != k and meta[j][0] != name and meta[j][1] <= b and meta[j][2] >= a]
    # a shape lying over much of this one (an empire composite, a larger entity) is not a neighbour: it does not block
    oth = [o for o in oth if o.intersection(g).area <= OVERLAP * g.area]
    oth += [geoms[j] for j in _G['extra'].get(k, [])]
    f = fit(g, L, unary_union(oth) if oth else None, keep_islands=k not in _G['no_islands'])
    return k, (json.loads(json.dumps(f.__geo_interface__)) if f is not None and not f.is_empty else None)


def fit_many(geoms, meta, land, ids=None, others=None, extra=None, no_islands=(), procs=2):
    """geoms: {k: shapely}; meta: {k: (entity name, from, to)} for geoms and others; ids: the keys to fit (default all of
    geoms); others: {k: shapely} more shapes counted as contemporaries (not fitted); extra: {k: [keys]} shapes always
    counted (e.g. a piece's siblings); no_islands: keys fitted with keep_islands=False. Returns {k: GeoJSON geometry or None}."""
    from shapely.strtree import STRtree
    allg = dict(geoms); allg.update(others or {})
    keys = sorted(allg)
    _G.update(land=land, geoms=allg, meta=meta, keys=keys, tree=STRtree([allg[k] for k in keys]), extra=extra or {},
              no_islands=set(no_islands))
    ids = sorted(ids if ids is not None else geoms)
    if procs > 1:
        with mp.get_context('fork').Pool(procs) as pool:
            res = pool.map(_work, ids, chunksize=64)
    else:
        res = [_work(k) for k in ids]
    return dict(res)
