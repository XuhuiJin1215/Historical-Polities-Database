"""Per-polity-year map resolver (Stage 5b, S524; S523 D2-D4). Standard library only; used by build.py (maps.json) and
by the coverage report (`python scripts/maps.py --report [YEARS]`).

For every year of a polity's spans the resolver picks one of five modes (S523 §1-2):
  f  fill     Cliopatria shapes alive that year, from the polity's drawable crosswalk rows
  n  nearest  no shape that year: the shapes of the nearest year within NEAR_YEARS (drawn lighter, "shape from year Y")
  c  circle   no shape within reach: an equal-area circle at the capital, sized from the phase's area figure ("approximate extent")
  p  pin      a capital but no area figure
  x  none     no capital with coordinates
Which crosswalk rows are drawn, and how, is data (schema v1.28, S525): `crosswalk_cliopatria.draw` is fill (the polity's
own territory: filled), outline (a larger entity, a union, league or system of states, or a composite: outline on the polity
page only) or colony (colonies and dependencies: the hatched layer of 5g); `draw_years` (FROM:TO;...) limits the years
whose shapes a row may use (S525: where a Cliopatria layer carries another territory or a stray fragment inside the
polity's years). In a year with a same/contains shape, part shapes are not filled (S524 D2). Rows without `draw` (none
since S525) fall back to the S524 area test: same/contains/composite filled; part filled when Cliopatria's largest area
<= PART_FILL x ours, outlined when > PART_OUTLINE x, in between outlined and reported as review. Rows naming a Cliopatria
RELATION entity (an alliance, vassalage or personal union: two states' land together) are always outlines (S524 D3).
Cliopatria's last year (geo/manifest.json `present_from`, 2024) stands for the present.
S529 (Stage 5g, schema v1.30): shapes of rows with `hatch_years` are drawn as their solid piece (geo/pieces.csv, written by
build_layers.py); their pieces outside the home countries, the shapes of `colony` rows and the last territory of polities
under administration form the hatched layer, `maps.json` `h` (see hatched()).
"""
import collections, csv, json, os, sys

NEAR_YEARS = 50          # S523 D3 a
KEY_CHANGE, KEY_MAX = 0.10, 6
PEAK_IN_OUR_PHASE = True       # S528 D2: the strip's peak inside the phase with our largest area figure   # S523 D13 a: a phase boundary joins the strip on a >= 10 % area change; at most 6 maps
PART_FILL, PART_OUTLINE = 1.6, 2.5
CAP_ROLE_ORDER = ('seat', 'official', 'secondary', 'centre')    # centre v1.29 (S526): the realm's centre where no capital is known


def _read(path):
    with open(path, encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f))


def _years(a, b):
    """Historical years a..b inclusive, without year 0."""
    return (y for y in range(a, b + 1) if y != 0)


def load_geo(repo):
    gdir = os.path.join(repo, 'geo')
    if not os.path.exists(os.path.join(gdir, 'manifest.json')):
        return None
    with open(os.path.join(gdir, 'manifest.json'), encoding='utf-8') as f:
        man = json.load(f)
    shapes = _read(os.path.join(gdir, 'shapes.csv'))
    for s in shapes:
        s['k'], s['from'], s['to'], s['area_km2'] = int(s['k']), int(s['from']), int(s['to']), float(s['area_km2'])
    return man, shapes


class Resolver:
    def __init__(self, repo, present, D=None, V=None, pieces=True):
        geo = load_geo(repo)
        if geo is None:
            raise FileNotFoundError('geo/manifest.json missing: run scripts/build_maps.py first')
        self.man, shapes = geo
        self.present = present
        pf = self.man['present_from']
        T = D or {n: _read(os.path.join(repo, f'data/{n}.csv')) for n in
                  ('polities', 'spans', 'phases', 'measures', 'polity_attributes', 'crosswalk_cliopatria', 'administrations')}
        self.T = T
        places = {p['id']: p for p in (V['places'] if V else _read(os.path.join(repo, 'vocab/places.csv')))}
        self.by_name = collections.defaultdict(list)
        for s in shapes:
            to = present if s['to'] >= pf else s['to']
            self.by_name[s['name']].append((s['from'], to, s['k']))
        self.relation_names = {s['name'] for s in shapes if s['type'] == 'RELATION'}
        self.label = {s['k']: (float(s['label_lon']), float(s['label_lat'])) for s in shapes if s.get('label_lon')}   # S527: name positions
        self.k_area = {s['k']: s['area_km2'] for s in shapes}       # S528: Cliopatria's own area of each shape (never measured from geo/)
        self.k_name = {s['k']: s['name'] for s in shapes}
        self._segs = {}
        # S529 (5g): pieces cut by build_layers.py from the shapes of rows with hatch_years: (pid, k) -> [(from, to, core, hatch)]
        self.split = collections.defaultdict(list)
        self.piece_country, self.piece_src, self.piece_eras = {}, {}, []
        ppath = os.path.join(repo, 'geo', 'pieces.csv')
        if pieces and os.path.exists(ppath):
            runs = collections.defaultdict(lambda: [None, []])
            for r in _read(ppath):
                g, k = int(r['g']), int(r['src'])
                self.k_area[g] = float(r['area_km2']); self.k_name[g] = self.k_name.get(k, '')
                self.label[g] = (float(r['label_lon']), float(r['label_lat']))
                self.piece_country[g], self.piece_src[g] = r['country'], k
                x = runs[(r['polity_id'], k, int(r['from']), int(r['to']))]
                if r['kind'] == 'core':
                    x[0] = g
                else:
                    x[1].append(g)
            for (pid, k, a, b), (core, hatch) in runs.items():
                self.split[(pid, k)].append((a, b, core, tuple(sorted(hatch))))
            self.piece_eras = [e['id'] for e in self.man.get('pieces', {}).get('eras', [])]
        self._hatch = collections.defaultdict(lambda: collections.defaultdict(list))   # pid -> piece -> [years]
        ent_area = {n: max(s['area_km2'] for s in shapes if s['name'] == n) for n in self.by_name}
        self.pids = [p['polity_id'] for p in T['polities']]
        self.spans = collections.defaultdict(list)
        for r in T['spans']:
            self.spans[r['polity_id']].append((int(r['start']), int(r['end']) if r['end'] else present))
        meas = {r['scope_id']: r for r in T['measures']}
        self.phase_area = collections.defaultdict(list)          # pid -> [(start, end, km2)]
        our_max = {}
        for ph in T['phases']:
            m = meas.get(ph['phase_id'])
            a = float(m['area_kkm2']) * 1000 if m and m['area_kkm2'] else None
            self.phase_area[ph['polity_id']].append((int(ph['start']), int(ph['end']) if ph['end'] else present, a))
            if a:
                our_max[ph['polity_id']] = max(our_max.get(ph['polity_id'], 0), a)
        for pid in self.pids:                                    # legacy polity-level row when no phase has a figure
            m = meas.get(pid)
            if pid not in our_max and m and m['area_kkm2']:
                our_max[pid] = float(m['area_kkm2']) * 1000
        self.our_max = our_max
        self.caps = collections.defaultdict(list)                # pid -> [(start, end, rank, lon, lat, place)]
        for r in T['polity_attributes']:
            if r['attribute'] != 'capital':
                continue
            pl = places.get(r['value_id'])
            if not pl or not pl.get('lat'):
                continue
            rank = CAP_ROLE_ORDER.index(r['role']) if r['role'] in CAP_ROLE_ORDER else len(CAP_ROLE_ORDER)
            s = int(r['start']) if r['start'] else -10 ** 6
            e = int(r['end']) if r['end'] else present
            self.caps[r['polity_id']].append((s, e, rank, round(float(pl['lon']), 3), round(float(pl['lat']), 3), r['value_id']))
        # crosswalk classes
        self.rows = collections.defaultdict(list)                # pid -> [(name, relation, class, ratio)]
        self.windows = {}                                        # (pid, name) -> [(lo, hi), ...] from draw_years (S525)
        for r in T['crosswalk_cliopatria']:
            n, rel = r['cliopatria_name'], r['relation']
            if r.get('draw_years'):
                self.windows[(r['polity_id'], n)] = _windows(r['draw_years'])
            ratio = ent_area[n] / our_max[r['polity_id']] if n in ent_area and our_max.get(r['polity_id']) else None
            if n not in self.by_name:
                cls = 'missing'
            elif n in self.relation_names:
                cls = 'relation'                                 # two states' land together: never a fill (S524)
            elif r.get('draw'):
                cls = r['draw']
            elif rel in ('same', 'contains', 'composite'):
                cls = 'fill'
            elif ratio is not None and ratio <= PART_FILL:
                cls = 'fill'
            elif ratio is not None and ratio > PART_OUTLINE:
                cls = 'outline'
            else:
                cls = 'review'
            self.rows[r['polity_id']].append((n, rel, cls, None if ratio is None else round(ratio, 2)))

    # ---------- one polity ----------
    def _shapes(self, pid, n):
        """The entity's shapes (from, to, k), clipped to the row's draw_years (S525)."""
        win = self.windows.get((pid, n))
        if not win:
            return self.by_name[n]
        return [(max(a, lo), min(b, hi), k) for a, b, k in self.by_name[n] for lo, hi in win if max(a, lo) <= min(b, hi)]

    def _fill_shapes(self, pid):
        """(from, to, k, tier): tier 1 = same/contains (the polity's own shape or a piece of it), tier 2 = part/composite."""
        return [x + (1 if rel in ('same', 'contains') else 2,)
                for n, rel, cls, _ in self.rows[pid] if cls == 'fill' for x in self._shapes(pid, n)]

    @staticmethod
    def _alive(fills, y):
        """Shapes alive in y; tier-1 shapes win over tier-2 ones in the same year (S524: a polity's own shape is not
        overdrawn by a larger composite, e.g. Great Britain 1750 without the "(British Empire)" composite)."""
        now = [(k, t) for a, b, k, t in fills if a <= y <= b]
        top = min((t for _, t in now), default=None)
        return sorted(k for k, t in now if t == top)

    def _area(self, pid, y):
        hits = [a for s, e, a in self.phase_area[pid] if s <= y <= e and a]
        return hits[0] if hits else self.our_max.get(pid)

    def _capital(self, pid, y):
        caps = self.caps[pid]
        now = sorted((c for c in caps if c[0] <= y <= c[1]), key=lambda c: (c[2], -c[0]))
        if now:
            return now[0], False
        if not caps:
            return None, False
        near = min(caps, key=lambda c: (min(abs(y - c[0]), abs(y - c[1])), c[2]))
        return near, True                                        # a capital of another year (flagged)

    def segments(self, pid):
        """[[y0, y1, mode, payload], ...] over the polity's spans; consecutive equal years merged (cached)."""
        if pid not in self._segs:
            self._segs[pid] = self._segments(pid)
        return self._segs[pid]

    def _sub(self, pid, ks, y, at):
        """S529: a shape split by hatch_years is drawn as its core piece; its hatched pieces go to the hatched layer in
        year `at` (the year shown; `y` is the year whose shapes are drawn, another one for a nearby-year territory)."""
        out = []
        for k in ks:
            hit = next((x for x in self.split.get((pid, k), ()) if x[0] <= y <= x[1]), None)
            if hit is None:
                out.append(k)
                continue
            if hit[2] is not None:
                out.append(hit[2])
            for g in hit[3]:
                self._hatch[pid][g].append(at)
        return tuple(sorted(out))

    def _segments(self, pid):
        fills = self._fill_shapes(pid)
        out = []
        for s0, s1 in sorted(self.spans[pid]):
            for y in _years(s0, s1):
                now = self._alive(fills, y)
                if now:
                    st = ('f', self._sub(pid, now, y, y))
                    if not st[1]:       # S533: a filled year with nothing to draw (a split with no core) breaks the Year map
                        raise SystemExit(f'maps: {pid} {y}: the shapes {sorted(now)} leave nothing solid to draw '
                                         '(geo/pieces.csv has no core piece; see validate.py V42)')
                else:
                    best = None
                    for a, b, k, _ in fills:
                        d, yy = (a - y, a) if y < a else (y - b, b)
                        if d <= NEAR_YEARS and (best is None or d < best[0] or (d == best[0] and yy < best[1])):
                            best = (d, yy)
                    if best:
                        yy = best[1]
                        st = ('n', (self._sub(pid, self._alive(fills, yy), yy, y), yy))
                        if not st[1][0]:   # S533: as above, for a nearby year's territory
                            raise SystemExit(f'maps: {pid} {y} (drawn as {yy}): nothing solid to draw (no core piece)')
                    else:
                        cap, other = self._capital(pid, y)
                        if cap is None:
                            st = ('x', None)
                        else:
                            a = self._area(pid, y)
                            pt = (cap[3], cap[4], cap[5]) + (('other',) if other else ())
                            st = ('c', (round(a),) + pt) if a else ('p', pt)
                if out and out[-1][2] == st[0] and out[-1][3] == st[1] and _next(out[-1][1]) == y:
                    out[-1][1] = y
                else:
                    out.append([y, y, st[0], st[1]])
        return out

    def outlines(self, pid):
        return sorted(x for n, _, cls, _ in self.rows[pid] if cls in ('outline', 'review', 'relation') for x in self._shapes(pid, n))

    def colonies(self, pid):
        """Shapes of rows classed `colony` (the `draw` column, from 5c): the hatched layer of 5g (S523 D5), clipped to the
        polity's spans (S529: an empire's composite serves each of its regimes only in that regime's years)."""
        out = []
        for n, _, cls, _ in self.rows[pid]:
            if cls != 'colony':
                continue
            for a, b, k in self._shapes(pid, n):
                for s0, s1 in self.spans[pid]:
                    lo, hi = max(a, s0), min(b, s1)
                    if lo <= hi:
                        out.append((lo, hi, k))
        return sorted(out)

    JOINT = ('occupation_zone', 'condominium', 'international_administration')

    def _admins_at(self, ad, y):
        """The administering polities of an administration in year y: all alive ones for a joint type (zones, condominium,
        international administration), otherwise the first alive one (the list names the effective administrator first and
        later ones after it, e.g. French Madagascar: the French regimes in turn, then Britain in 1942)."""
        alive = [q for q in ad['admin_polity_ids'].split(';') if q in self.spans and self.alive(q, y)]
        return alive if ad['type'] in self.JOINT else alive[:1]

    def alive(self, pid, y):
        return any(a <= y <= b for a, b in self.spans[pid])

    def hatched(self):
        """The hatched layer (S529, Stage 5g; S523 D5, D12; S527 D10): [[id, from, to, [owners], kind, ref], ...]
        kind s = a piece of the owner's own shape outside its home countries (ref: present-day country code);
             c = a shape of the owner's `colony` crosswalk rows (ref: '');
             d = the territory of a polity that became an administration (protectorate, colony, occupation …) of the owners,
                 drawn from its last shape in the years after its span ends, while an administration that begins then lasts,
                 for at most NEAR_YEARS (ref: the administrations' ids; several administrations or administrators, as in a
                 partition or zones of occupation: one entry, drawn neutral on the site)."""
        out = []
        for pid in self.pids:
            self.segments(pid)
        for pid in self.pids:
            for g, ys in self._hatch.get(pid, {}).items():
                for a, b in _runs(sorted(set(ys))):
                    out.append([g, a, b, [pid], 's', self.piece_country.get(g, '')])
            for a, b, k in self.colonies(pid):
                out.append([k, a, b, [pid], 'c', ''])
        # d: per native polity and year, every administration of it alive then; a partition (several administrations or
        # administrators) is one entry with all of them (drawn neutral on the site), not one full shape per occupier
        nat = collections.defaultdict(list)
        for ad in self.T.get('administrations', []):
            N = ad['native_polity_id']
            if N and N in self.spans and ad['admin_polity_ids']:
                nat[N].append(ad)
        for N, ads in sorted(nat.items()):
            e_n = max(b for _, b in self.spans[N])
            seg = next((g for g in self.segments(N) if g[0] <= e_n <= g[1]), None)
            if not seg or seg[2] not in 'fn':
                continue
            ids = seg[3] if seg[2] == 'f' else seg[3][0]
            runs = collections.defaultdict(list)
            for y in _years(_next(e_n), e_n + NEAR_YEARS):
                if self.alive(N, y):
                    continue
                now = [ad for ad in ads if int(ad['start']) - 1 <= e_n < (int(ad['end']) if ad['end'] else self.present)
                       and int(ad['start']) <= y <= (int(ad['end']) if ad['end'] else self.present)]
                ow = tuple(dict.fromkeys(q for ad in now for q in self._admins_at(ad, y)))
                if ow:
                    runs[(ow, tuple(ad['admin_id'] for ad in now))].append(y)
            for (ow, aids), ys in runs.items():
                for a_, b_ in _runs(ys):
                    for k in ids:
                        out.append([k, a_, b_, list(ow), 'd', list(aids)])
        return sorted(out, key=lambda x: (x[1], x[0], x[3]))

    # ---------- the polity page's Map tab (S528, Stage 5f) ----------
    def seg_area(self, seg):
        """Area drawn for a run of years (km2): Cliopatria's own area of the shapes (f, n) or the circle's recorded area (c)."""
        a, b, m, p = seg
        if m == 'f':
            return sum(self.k_area.get(k, 0) for k in p)
        if m == 'n':
            return sum(self.k_area.get(k, 0) for k in p[0])
        if m == 'c':
            return float(p[0])
        return None

    def peak_year(self, pid, segs=None):
        """The strip's peak (S523 §8: Cliopatria's largest, checked against our measures): the largest drawn area inside the
        phase with our largest area figure, so that land our measures leave out (protectorates, occupations, a claimed
        hinterland) does not choose the peak; Cliopatria's largest overall when that phase has no territory drawn."""
        segs = segs if segs is not None else [g for g in self.segments(pid) if g[2] != 'x']
        sized = [g for g in segs if self.seg_area(g)]
        shaped = [g for g in sized if g[2] in 'fn'] or sized          # a territory beats a circle for the peak
        if not shaped:
            return None
        ph = [x for x in self.phase_area[pid] if x[2]]
        if ph and PEAK_IN_OUR_PHASE:
            top = max(a for _, _, a in ph)
            best = None
            for s0, s1, a in ph:
                if a != top:
                    continue
                for g in shaped:
                    lo, hi = max(g[0], s0), min(g[1], s1)
                    if lo <= hi and (best is None or self.seg_area(g) > best[0]):
                        best = (self.seg_area(g), lo if lo != 0 else 1)
            if best:
                return best[1]
        return max(shaped, key=lambda g: (self.seg_area(g), -g[0]))[0]

    def key_years(self, pid):
        """The key-year strip (S523 D11 a, D13 a): first, peak and last always; a phase boundary only when the drawn area
        changed by >= KEY_CHANGE since the last kept map; at most KEY_MAX maps (the largest changes win). Maps that would look
        the same as the one before (same shapes or the same circle) are merged; fewer than two maps: no strip.
        Returns [[year, codes], ...] in time order; codes: f first, p peak, l last, b phase boundary."""
        segs = [g for g in self.segments(pid) if g[2] != 'x']
        if not segs:
            return []
        def seg_at(y):
            return next((g for g in segs if g[0] <= y <= g[1]), None)
        def content(g):
            return None if g is None else (g[2], json.dumps(g[3]) if g[2] in 'fn' else json.dumps(g[3][:3]) if g[2] == 'c' else json.dumps(g[3][:2]))
        first, last = segs[0][0], segs[-1][1]
        peak = self.peak_year(pid, segs)
        fixed = {first: 'f'}
        fixed[last] = fixed.get(last, '') + 'l'
        if peak is not None:
            fixed[peak] = fixed.get(peak, '') + 'p'
        bounds = sorted({s for s, e, _ in self.phase_area[pid] if first < s <= last and s not in fixed and seg_at(s)})
        kept, cand = dict(fixed), []
        last_area = None
        for y in sorted(set(fixed) | set(bounds)):
            g = seg_at(y)
            a = self.seg_area(g) if g else None
            if y in fixed:
                if a:
                    last_area = a
                continue
            if a and last_area and abs(a - last_area) / max(a, last_area) >= KEY_CHANGE:
                cand.append((abs(a - last_area) / max(a, last_area), y))
                last_area = a
        room = max(0, KEY_MAX - len(fixed))
        for _, y in sorted(cand, key=lambda c: (-c[0], c[1]))[:room]:
            kept[y] = 'b'
        out = []
        for y in sorted(kept):
            c = content(seg_at(y))
            if out and out[-1][2] == c:
                out[-1][1] = ''.join(dict.fromkeys(out[-1][1] + kept[y]))     # the same map: one picture, both reasons
                continue
            out.append([y, kept[y], c])
        return [[y, ''.join(sorted(code, key='fbpl'.index))] for y, code, _ in out] if len(out) >= 2 else []

    def page(self, pid):
        """The polity file's `map` block: key years, Cliopatria areas of its shapes (thousand km2) and the names of
        the outline and colony shapes (S528)."""
        ks = {k for g in self.segments(pid) if g[2] in 'fn' for k in (g[3] if g[2] == 'f' else g[3][0])}
        ol = {k for _, _, k in self.outlines(pid)} | {k for _, _, k in self.colonies(pid)}
        out = {'ky': self.key_years(pid),
               'ka': {str(k): round(self.k_area[k] / 1000, 1) for k in sorted(ks | ol) if k in self.k_area},
               'kn': {str(k): self.k_name[k] for k in sorted(ol)}}
        return {k: v for k, v in out.items() if v}

    def json(self):
        pol = {}
        for pid in self.pids:
            seg = [[a, b, m] + ([list(p[0]), p[1]] if m == 'n' else [list(p)] if p is not None else [])
                   for a, b, m, p in self.segments(pid)]
            o, col = self.outlines(pid), self.colonies(pid)
            pol[pid] = {'s': seg, **({'o': [[k, a, b] for a, b, k in o]} if o else {}),
                        **({'k': [[k, a, b] for a, b, k in col]} if col else {}),
                        'x': [[n, rel, cls] + ([r] if r is not None else []) for n, rel, cls, r in self.rows[pid]] or None}
            if pol[pid]['x'] is None:
                del pol[pid]['x']
        h = self.hatched()
        # S527 (5e): the label point of every drawn shape (pole of inaccessibility, from geo/shapes.csv) for the site's names
        used = sorted({k for p in pol.values() for g in p['s'] if g[2] in 'fn' for k in g[3]} | {x[0] for x in h})
        lp = {str(k): [round(self.label[k][0], 1), round(self.label[k][1], 1)] for k in used if k in self.label}
        man = self.man
        return {'release': man['cliopatria_release'], 'credit_en': man['credit_en'], 'credit_zh': man['credit_zh'],
                'near_years': NEAR_YEARS, 'eras': [[e['id'], e['from'], e['to']] for e in man['eras']], 'lp': lp,
                'pe': self.piece_eras, 'here': man.get('here'), 'h': h,
                'hn': {str(k): self.k_name[k] for k in sorted({x[0] for x in h if x[4] == 'c'})}, 'polities': pol}


def _windows(v):
    """draw_years 'FROM:TO;...' -> [(lo, hi), ...]; an empty end is open (S525; validate.parse_draw_years checks the form)."""
    out = []
    for part in v.split(';'):
        lo, hi = part.split(':')
        out.append((int(lo) if lo else -10 ** 6, int(hi) if hi else 10 ** 6))
    return out


def _next(y):
    return 1 if y == -1 else y + 1


def _runs(ys):
    """Sorted years -> [(from, to), ...] of consecutive years (no year 0)."""
    out = []
    for y in ys:
        if out and _next(out[-1][1]) == y:
            out[-1][1] = y
        else:
            out.append([y, y])
    return [tuple(x) for x in out]


def report(repo, years, present=2026):
    R = Resolver(repo, present)
    print(f'Cliopatria {R.man["cliopatria_release"]}; nearest year <= {NEAR_YEARS}; classes from crosswalk_cliopatria.draw (S525)')
    cls = collections.Counter(c for rows in R.rows.values() for _, _, c, _ in rows)
    print('crosswalk rows by class:', dict(cls))
    segs = {pid: R.segments(pid) for pid in R.pids}
    print(f'{"year":>6} {"alive":>5} {"fill":>5} {"near":>5} {"circle":>6} {"pin":>4} {"none":>4}  (capital of another year)')
    for Y in years:
        c = collections.Counter(); other = 0
        for pid, ss in segs.items():
            for a, b, m, p in ss:
                if a <= Y <= b:
                    c[m] += 1
                    other += bool(m in 'cp' and p and p[-1] == 'other')
                    break
        print(f'{Y:>6} {sum(c.values()):>5} {c["f"]:>5} {c["n"]:>5} {c["c"]:>6} {c["p"]:>4} {c["x"]:>4}  ({other})')
    return R, segs


if __name__ == '__main__':
    if '--report' in sys.argv:
        ys = [int(x) for x in sys.argv[sys.argv.index('--report') + 1:]] or \
             [-1000, -200, 100, 600, 1000, 1250, 1450, 1600, 1750, 1850, 1900, 1950, 2000, 2026]
        report('.', ys)
