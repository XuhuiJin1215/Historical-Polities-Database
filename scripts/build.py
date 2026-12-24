"""Build the website data from the canonical CSVs (schema v1.11, §5).

Usage (from the repo root):
    python scripts/build.py                 # -> ../build/data/  (outside repo/, so it is never uploaded by hand)
    python scripts/build.py --out site/data # e.g. inside a GitHub Actions deploy job
    python scripts/build.py --force         # build even if the validator reports errors
Standard library only.

Output:
    meta.json            build date, present year, versions, counts
    vocab.json           every vocabulary term and enum label (EN/ZH), keyed by id
    index.json           one compact row per polity: overview table + Query by Year
    unions.json          every personal union (schema v1.5): name, years, members with their years
    administrations.json non-polity territories (schema v1.7): type, years, administering polities, the one counted to
    media.json           flag images (schema v1.9): local file name, licence, author and credit, Commons page, for credits
    events.json          every stored event (schema v1.8) with its polity links, for Query by Year and event pages
    lineages.json        every lineage with its members in order (S386, Stage 4)
    years.json           compact per-polity rows for Query by Year: spans, dated names, phases, rulers, government, capital,
                         overlords, unions (S386); leading religion `l` for the Year map (S527); each phase row ends with its area
                         (thousand km²) and population (millions) since S556 (redesign R3)
    home.json            S547: summaries for the Explore home (event density, the polity counts of the language,
                         religion, people and government families, the Not included groups; S559);
                         written by explore_home.py from the other outputs
    retired.json         retired polity ID -> its replacement, for redirects of old links (S386)
    attributes.json      v1.33 (S540): per attribute (language, religion, ethnic group, government type), each term's polity rows
                         [polity, role, start, end, primary], for the Explore blocks (start/end empty = the polity's own)
    exclusions.json      candidates screened out (schema v1.10) merged with the polities removed since Stage 2 (retired IDs
                         without a replacement), for a "Not included" list (S81 D3; display decided in Stage 4)
    maps.json            v1.27 (S524): per polity, the map mode of each run of years (Cliopatria shapes, nearest-year shapes,
                         circle, pin or none), outlines and the crosswalk classes, label points `lp` (S527); read with geo/
                         (scripts/maps.py)
    polity/P00001.json   everything about one polity (spans, attributes, phases, ratings, rulers, relations, names, lineage, unions,
                         and `timeline`: entries derived from the tables merged with the stored events, standards §4a D3;
                         `map` (S528, Stage 5f): the Map tab's key years, Cliopatria areas and outline names, from maps.py)
All computed values (start/end, durations, phase scores, Overall, peak phase score) exist only here, never in the CSVs.
"""
import argparse, csv, collections, datetime, json, os, shutil, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import changelog                              # S449: the change log in parts

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from fetch_media import media_filename, commons_url      # v1.9: same local names as the fetch script
SCHEMA_VERSION, STANDARDS_VERSION, RUBRIC_VERSION = '1.35', '1.91', '4.7'
SITE_VERSION = '3.0'           # S552 (Xuhui #7): the release this build becomes (tag v3.0, S559), shown first in the footer; raised with every release
FACTS_CHECKED_TO = '2026-06'   # S533: present-day facts checked to this month (YYYY-MM); set by each present-day update (U)
ADMIN_COUNTED = {'colony', 'protectorate', 'mandate', 'trust_territory', 'leased_territory', 'condominium'}   # standards §7b
METHOD_ZH = {'census': '普查', 'published': '文献', 'gis': '地图测算', 'derived': '推算', 'estimate': '估计'}
DIMS = ('dur', 'area', 'pop', 'econ', 'mil', 'cult', 'tech', 'gov', 'soc')
WEIGHT = dict(dur=1, area=2, pop=2, econ=3, mil=3, cult=3, tech=3, gov=2, soc=1)
GV = {'S': 5, 'A': 4, 'B': 3, 'C': 2, 'D': 1}
VG = {v: k for k, v in GV.items()}
ATTRS = ('ethnic_group', 'language', 'religion', 'ideology', 'capital', 'government_type')
CAP_RANK = {'seat': 0, 'official': 1, 'secondary': 2, 'centre': 3}      # as maps.CAP_ROLE_ORDER (S557)
ROLE_ORDER = ['party_leader', 'effective_ruler', 'monarch', 'head_of_state', 'head_of_government', 'regent',
              'governor_general', 'rival_claimant']

def read(repo, path):
    with open(os.path.join(repo, path), encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f))

def num(v):
    if v in ('', None):
        return None
    f = float(v)
    return int(f) if f.is_integer() else f

def yr(v):
    return int(v) if v not in ('', None) else None

BAND_ROLES = ('predominant', 'majority', 'major', 'minor', 'small', 'minimal')


def outside(a, b, windows):
    """The parts of the years a..b outside the merged, sorted windows [[w0, w1], …] (v1.34, the empire view)."""
    out = []
    for w0, w1 in windows:
        if w1 < a or w0 > b:
            continue
        if a < w0:
            out.append((a, w0 - 1))
        a = w1 + 1
        if a > b:
            return out
    out.append((a, b))
    return out


def slim(d):
    """Drop empty values to keep the JSON small (None, '', [], {})."""
    return {k: v for k, v in d.items() if v not in (None, '', [], {})}

def years_between(start, end):
    """Duration convention of the rubric: end - start, minus one when crossing the era (no year 0)."""
    return end - start - (1 if start < 0 < end else 0)

def score(grades):
    return sum(GV[grades[d]] * WEIGHT[d] for d in DIMS)

def label(r, lang):
    q = r[f'qualifier_{lang}']
    n = r[f'name_{lang}']
    return (f'{n} ({q})' if lang == 'en' else f'{n}（{q}）') if q else n

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--repo', default='.')
    ap.add_argument('--out', default=None, help='output folder (default: ../build/data relative to the repo)')
    ap.add_argument('--force', action='store_true')
    a = ap.parse_args()
    repo = os.path.abspath(a.repo)
    out = os.path.abspath(a.out) if a.out else os.path.join(os.path.dirname(repo), 'build', 'data')

    v = subprocess.run([sys.executable, os.path.join(HERE, 'validate.py'), '--repo', repo, '--max', '5'],
                       capture_output=True, text=True, encoding='utf-8')
    if v.returncode != 0 and not a.force:
        print(v.stdout)
        sys.exit('Build stopped: the validator reports errors (use --force to build anyway).')
    present = datetime.date.today().year

    D = {n: read(repo, f'data/{n}.csv') for n in ('polities', 'spans', 'phases', 'measures', 'ratings', 'polity_attributes',
                                                    'rulers', 'polity_names', 'relations', 'lineages', 'unions', 'union_members', 'sources',
                                                    'administrations', 'events', 'event_polities', 'flags', 'media',
                                                    'exclusions', 'crosswalk_cliopatria', 'retired_ids')}
    vocab_files = ('regions', 'countries', 'ethnic_groups', 'languages', 'religions', 'ideologies', 'places', 'government_types',
                   'titles', 'event_types')
    V = {n: read(repo, f'vocab/{n}.csv') for n in vocab_files}

    # ---------- vocab.json ----------
    vocab = {}
    for n, rows in V.items():
        vocab[n] = {t['id']: slim({k: (num(val) if k in ('lat', 'lon', 'sort') else val) for k, val in t.items() if k != 'id'})
                    for t in rows}
    enums = collections.defaultdict(dict)
    for e in read(repo, 'vocab/enums.csv'):
        enums[e['field']][e['value']] = {'en': e['en'], 'zh': e['zh']}
    vocab['enums'] = dict(enums)

    # ---------- group child rows by polity ----------
    spans, phases, attrs, rulers, names = (collections.defaultdict(list) for _ in range(5))
    for r in D['spans']: spans[r['polity_id']].append(r)
    for r in D['phases']: phases[r['polity_id']].append(r)
    for r in D['polity_attributes']: attrs[r['polity_id']].append(r)
    for r in D['rulers']: rulers[r['polity_id']].append(r)
    for r in D['polity_names']: names[r['polity_id']].append(r)
    rel_out, rel_in = collections.defaultdict(list), collections.defaultdict(list)
    for r in D['relations']:
        rel_out[r['from_id']].append(r); rel_in[r['to_id']].append(r)
    meas = {r['scope_id']: r for r in D['measures']}
    rat = {r['scope_id']: r for r in D['ratings']}
    lineage_members = collections.defaultdict(list)
    for p in D['polities']:
        if p['lineage_id']:
            lineage_members[p['lineage_id']].append(p['polity_id'])
    lineages = {l['lineage_id']: l for l in D['lineages']}
    sources = {s['source_id']: s for s in D['sources']}
    pol = {p['polity_id']: p for p in D['polities']}
    # personal unions (schema v1.5): union_id -> members sorted by start; polity_id -> its membership rows
    union_rows = {u['union_id']: u for u in D['unions']}
    union_members, memberships = collections.defaultdict(list), collections.defaultdict(list)
    for r in sorted(D['union_members'], key=lambda r: (int(r['start']), r['polity_id'])):
        union_members[r['union_id']].append(r); memberships[r['polity_id']].append(r)
    def member_json(r):
        q = pol[r['polity_id']]
        return slim({'id': r['polity_id'], 'en': label(q, 'en'), 'zh': label(q, 'zh'), 'start': int(r['start']),
                     'end': yr(r['end']), 'note_en': r['note_en'], 'note_zh': r['note_zh']})
    def union_span(uid):
        ms = union_members[uid]
        ends = [yr(m['end']) for m in ms]
        return min(int(m['start']) for m in ms), (None if None in ends else max(ends))
    unions_out = {}
    for uid, u in union_rows.items():
        us, ue = union_span(uid)
        unions_out[uid] = slim({'name_en': u['name_en'], 'name_zh': u['name_zh'], 'note_en': u['note_en'], 'note_zh': u['note_zh'],
                                'start': us, 'end': ue, 'members': [member_json(m) for m in union_members[uid]]})

    def phase_score(ph):
        r = rat.get(ph['phase_id'])
        if r:
            return score(r), 'computed'
        return (int(ph['legacy_score']) if ph['legacy_score'] else None), 'legacy'

    def measures_of(scope):
        m = meas.get(scope)
        if not m:
            return None
        out = {}
        for pre, v, y in (('area', 'area_kkm2', 'area_year'), ('population', 'population_m', 'population_year')):
            out.update({v: num(m[v]), y: yr(m[y]), f'{pre}_method': m[f'{pre}_method'], f'{pre}_source': m[f'{pre}_source'],
                        f'{pre}_certainty': m[f'{pre}_certainty']})
        out.update({'note_en': m['note_en'], 'note_zh': m['note_zh']})
        return slim(out)

    def polity_measures(pid):
        """v1.7 (S72 D9): once phases carry measures, the polity peak is the maximum over its phases (per value);
        otherwise the polity row (legacy)."""
        rows = [meas[ph['phase_id']] for ph in phases[pid] if ph['phase_id'] in meas]
        if not rows:
            return measures_of(pid)
        out = {'basis': 'phases'}
        for pre, v, y in (('area', 'area_kkm2', 'area_year'), ('population', 'population_m', 'population_year')):
            best = max((r for r in rows if r[v]), key=lambda r: float(r[v]), default=None)
            if best:
                out.update({v: num(best[v]), y: yr(best[y]), f'{pre}_method': best[f'{pre}_method'],
                            f'{pre}_source': best[f'{pre}_source'], f'{pre}_certainty': best[f'{pre}_certainty']})
        return slim(out)

    def fmt_area(kkm2):
        km2 = kkm2 * 1000
        if km2 >= 1e6:
            return f'{km2 / 1e6:.1f} million km²', f'{km2 / 1e4:,.0f}万平方公里'
        if km2 >= 1e4:
            return f'{km2:,.0f} km²', f'{km2 / 1e4:.1f}万平方公里'.replace('.0万', '万')
        if km2 < 10:                                    # micro-states (S477: Vatican 0.44 km², not "0 km²")
            return f'{km2:.2g} km²', f'{km2:.2g}平方公里'
        return f'{km2:,.0f} km²', f'{km2:,.0f}平方公里'

    def fmt_pop(m):
        if m >= 100:
            return f'{m:,.0f} million', ('%.2f' % (m / 100)).rstrip('0').rstrip('.') + '亿'
        if m >= 1:
            return f'{m:g} million', f'{m * 100:,.0f}万'
        if m * 1e6 < 1e4:                               # under 10,000 people: 882人, not 0.0882万 (S516)
            return f'{m * 1e6:,.0f}', f'{m * 1e6:,.0f}人'
        return f'{m * 1e6:,.0f}', f'{m * 100:g}万'

    def age_at(pid, end_year):
        """Years inside the polity's spans up to the end of a phase (standards §9.1, option B)."""
        total = 0
        for s in spans[pid]:
            s0, s1 = int(s['start']), (yr(s['end']) or present)
            if s0 > end_year:
                continue
            total += years_between(s0, min(s1, end_year))
        return total

    def why_of(scope, r, age):
        """Justifications per dimension (rubric v2.0 §R9). Qualitative lines come from ratings.csv; Duration, Area and
        Population lines are generated from the numbers when the row leaves them empty."""
        out = {}
        for d in DIMS:
            en, zh = r.get(f'{d}_why_en', ''), r.get(f'{d}_why_zh', '')
            if not en and d == 'dur' and age is not None:
                en, zh = f'Age at the end of the phase: {age} years.', f'阶段结束时已存续{age}年。'
            elif not en and d in ('area', 'pop'):
                m = meas.get(scope)
                pre = 'area' if d == 'area' else 'population'
                col, ycol = ('area_kkm2', 'area_year') if d == 'area' else ('population_m', 'population_year')
                if m and m[col]:
                    e, z = (fmt_area if d == 'area' else fmt_pop)(float(m[col]))
                    y = yr(m[ycol]) if m[ycol] else None
                    meth = m.get(f'{pre}_method', '')
                    ys_en = f' ({abs(y)} {"BCE" if y < 0 else "CE"}' + (f'; {meth}' if meth and meth != 'legacy' else '') + ')' if y else ''
                    ys_zh = f'（{"前" if y < 0 else ""}{abs(y)}年' + (f'；{METHOD_ZH.get(meth, meth)}' if meth and meth != 'legacy' else '') + '）' if y else ''
                    en, zh = f'Peak c. {e}{ys_en}.', f'高峰约{z}{ys_zh}。'
                else:
                    en, zh = 'Estimated; no recorded figure.', '估计值，暂无记录数据。'
            if en or zh:
                out[d] = slim({'en': en, 'zh': zh})
        return out or None

    def ruler_order(rows):
        """Appendix A.8: group by title; groups ordered by their first holder's start (party leader first on ties);
        chronological inside each group."""
        groups = collections.OrderedDict()
        for r in sorted(rows, key=lambda r: (yr(r['start']) if r['start'] else yr(r['end']), r['ruler_id'])):
            groups.setdefault(r['title_id'], []).append(r)
        def gkey(item):
            t, rs = item
            first = yr(rs[0]['start']) if rs[0]['start'] else yr(rs[0]['end'])
            return (first, ROLE_ORDER.index(rs[0]['role']) if rs[0]['role'] in ROLE_ORDER else 99)
        return [r for _, rs in sorted(groups.items(), key=gkey) for r in rs]

    # ---------- events (schema v1.8, standards v1.31 §4a) ----------
    ev = {e['event_id']: e for e in D['events']}
    ev_links = collections.defaultdict(list)          # event_id -> links
    pol_links = collections.defaultdict(list)         # polity_id -> links
    for r in D['event_polities']:
        ev_links[r['event_id']].append(r); pol_links[r['polity_id']].append(r)
    def ev_range(eid):
        e = ev[eid]
        return int(e['start']), (yr(e['end']) if e['end'] else present)
    def marked_by(pid, kind, year):
        """Stored events linked to pid whose `marks` is `kind` and whose years contain `year` (V34)."""
        return sorted(r['event_id'] for r in pol_links[pid]
                      if r['marks'] == kind and ev_range(r['event_id'])[0] <= year <= ev_range(r['event_id'])[1]) or None
    first_start = {pid: min(int(x['start']) for x in rows) for pid, rows in spans.items()}
    last_end = {pid: (yr(sorted(rows, key=lambda x: int(x['span_no']))[-1]['end'])) for pid, rows in spans.items()}
    REL_YEAR = {'succeeded_by': 'last_end', 'merged_into': 'last_end', 'split_from': 'first_start', 'restoration_of': 'first_start'}
    ORDER = {'event': 0, 'start': 1, 'restored': 1, 'end': 3, 'gap': 3}     # an event sorts before the boundary it marks
    def timeline_of(pid):
        """Derived entries (spans, relations, unions, dated status/capital/government rows) + stored events, by date."""
        out_, sp = [], sorted(spans[pid], key=lambda x: int(x['span_no']))
        for k, s_ in enumerate(sp):
            y0, y1 = int(s_['start']), yr(s_['end'])
            kind0 = 'start' if k == 0 else 'restored'
            out_.append(slim({'year': y0, 'kind': kind0, 'precision': s_['start_precision'], 'marked_by': marked_by(pid, 'start', y0)}))
            if y1 is not None:
                kind1 = 'end' if k == len(sp) - 1 else 'gap'
                out_.append(slim({'year': y1, 'kind': kind1, 'precision': s_['end_precision'], 'marked_by': marked_by(pid, 'end', y1)}))
        for r, direction, other in [(r, 'out', r['to_id']) for r in rel_out[pid]] + [(r, 'in', r['from_id']) for r in rel_in[pid]]:
            if r['type'] == 'claims_succession_of':
                continue
            y = yr(r['start'])
            if y is None and r['type'] in REL_YEAR:
                src = r['from_id']
                y = first_start.get(src) if REL_YEAR[r['type']] == 'first_start' else last_end.get(src)
            if y is None:
                continue
            out_.append(slim({'year': y, 'kind': 'relation', 'type': r['type'], 'direction': direction, 'other': other,
                              'end': yr(r['end']), 'note_en': r['note_en'], 'note_zh': r['note_zh']}))
            if r['end'] and r['type'] in ('vassal_of', 'member_of'):
                out_.append({'year': int(r['end']), 'kind': 'relation_end', 'type': r['type'], 'direction': direction, 'other': other})
        for m in memberships[pid]:
            out_.append({'year': int(m['start']), 'kind': 'union_join', 'union': m['union_id']})
            if m['end']:
                out_.append({'year': int(m['end']), 'kind': 'union_leave', 'union': m['union_id']})
        for r in attrs[pid]:
            if r['start'] and r['role'] not in ('predominant', 'majority', 'major', 'minor', 'small', 'minimal'):
                out_.append(slim({'year': int(r['start']), 'kind': 'attribute', 'attribute': r['attribute'], 'value': r['value_id'],
                                  'role': r['role'], 'precision': r['start_precision']}))
        for r in pol_links[pid]:
            e = ev[r['event_id']]
            out_.append(slim({'year': int(e['start']), 'kind': 'event', 'id': e['event_id'], 'end': yr(e['end']),
                              'ongoing': True if not e['end'] else None,
                              'month': yr(e['start_month']), 'day': yr(e['start_day']), 'type': e['type'],
                              'name_en': e['name_en'], 'name_zh': e['name_zh'], 'role': r['role'], 'marks': r['marks'],
                              'note_en': r['note_en'] or e['note_en'], 'note_zh': r['note_zh'] or e['note_zh']}))
        def when(x):            # a marked boundary takes the month and day of the event that marks it
            src = ev[x['marked_by'][0]] if x.get('marked_by') else x
            m_, d_ = (yr(src['start_month']), yr(src['start_day'])) if x.get('marked_by') else (x.get('month'), x.get('day'))
            return (x['year'], m_ or 0, d_ or 0, ORDER.get(x['kind'], 2))
        out_.sort(key=when)
        return out_ or None
    events_out = {eid: slim({'name_en': e['name_en'], 'name_zh': e['name_zh'], 'type': e['type'], 'start': int(e['start']),
                             'end': yr(e['end']), 'ongoing': True if not e['end'] else None,
                             'start_precision': e['start_precision'], 'end_precision': e['end_precision'],
                             'month': yr(e['start_month']), 'day': yr(e['start_day']), 'place': e['place_id'],
                             'wikidata': e['wikidata'], 'certainty': e['certainty'], 'source': e['source'],
                             'note_en': e['note_en'], 'note_zh': e['note_zh'],
                             'polities': [slim({'id': r['polity_id'], 'role': r['role'], 'marks': r['marks'],
                                                'note_en': r['note_en'], 'note_zh': r['note_zh']})
                                          for r in sorted(ev_links[eid], key=lambda r: r['polity_id'])]})
                  for eid, e in sorted(ev.items())}

    crosswalk = collections.defaultdict(list)                       # v1.10 (S82)
    for r in D['crosswalk_cliopatria']:
        crosswalk[r['polity_id']].append(r)
    # ---------- flags (schema v1.9, standards v1.32 §7c) ----------
    med = {m['commons_file']: m for m in D['media']}
    flags_of = collections.defaultdict(list)
    for r in sorted(D['flags'], key=lambda r: int(r['start'])):
        flags_of[r['polity_id']].append(r)
    def image_of(cf):
        """Local rendering (media/<name>) once fetch_media.py has recorded a free licence; else None (the site shows the
        neutral placeholder, standards §7c D12)."""
        m = med.get(cf)
        return f'media/{media_filename(cf, m["mime"])}' if m and m['licence'] in ('public_domain', 'cc0', 'cc_by', 'cc_by_sa') else None
    def flag_json(r):
        return slim({'start': int(r['start']), 'end': yr(r['end']), 'start_precision': r['start_precision'],
                     'end_precision': r['end_precision'], 'file': r['commons_file'], 'image': image_of(r['commons_file']),
                     'name_en': r['name_en'], 'name_zh': r['name_zh'], 'evidence': r['evidence'],
                     'primary': r['is_primary'] == 'true', 'certainty': r['certainty'], 'source': r['source'],
                     'note_en': r['note_en'], 'note_zh': r['note_zh']})
    def flags_in(pid, s0, s1):
        """Flags in use during [s0, s1] (a phase), in order."""
        return [r['commons_file'] for r in flags_of[pid]
                if int(r['start']) <= s1 and (yr(r['end']) or present) >= s0] or None
    media_out = {}
    for cf in sorted({r['commons_file'] for r in D['flags']}):
        m = med.get(cf)
        if m and image_of(cf):
            media_out[cf] = slim({'image': image_of(cf), 'licence': m['licence'], 'licence_name': m['licence_name'],
                                  'licence_url': m['licence_url'], 'author': m['author'], 'credit': m['credit'],
                                  'attribution_required': m['attribution_required'] == 'true', 'page': commons_url(cf),
                                  'width': num(m['width']) if m['width'] else None, 'height': num(m['height']) if m['height'] else None})

    os.makedirs(out, exist_ok=True)
    # Stage 5 maps (S524): one resolver for maps.json and the polity files' `map` block (S528, 5f)
    R_maps = None
    if os.path.exists(os.path.join(repo, 'geo', 'manifest.json')):
        import maps
        R_maps = maps.Resolver(repo, present, D, V)
    pdir = os.path.join(out, 'polity')
    if os.path.isdir(pdir):
        shutil.rmtree(pdir)          # no stale files for retired IDs
    os.makedirs(pdir)
    index = []
    for pid in sorted(pol):
        p = pol[pid]
        sp = sorted(spans[pid], key=lambda s: int(s['span_no']))
        start = int(sp[0]['start'])
        end = yr(sp[-1]['end'])                       # None = present
        duration = sum(years_between(int(s['start']), yr(s['end']) or present) for s in sp)
        # attributes
        primary = {}
        timeline = collections.defaultdict(list)
        empire_rows = collections.defaultdict(list)     # v1.34 (S545, S544 D2 c): home country + colonies
        for r in attrs[pid]:
            row = slim({'value': r['value_id'], 'role': r['role'], 'start': yr(r['start']), 'end': yr(r['end']),
                        'start_precision': r['start_precision'], 'end_precision': r['end_precision'],
                        'share_pct': num(r['share_pct']) if r['share_pct'] else None, 'share_year': yr(r['share_year']),
                        'primary': r['is_primary'] == 'true', 'certainty': r['certainty'], 'source': r['source'],
                        'note_en': r['note_en'], 'note_zh': r['note_zh']})
            if r['scope'] == 'empire':
                empire_rows[r['attribute']].append({**row, 'scope': 'empire'})
                continue
            timeline[r['attribute']].append(row)
            if r['is_primary'] == 'true':
                primary[r['attribute']] = r['value_id']
        # the "With colonies" view per axis: in the years an empire row covers, the empire rows replace the home prevalence rows
        # (cut around those years); status rows stay (standards v1.86 §7.1)
        attributes_empire = {}
        p_end = yr(sp[-1]['end']) or present
        for att, ers in empire_rows.items():
            win = sorted((e['start'] if e.get('start') is not None else start, e['end'] if e.get('end') is not None else p_end)
                         for e in ers)
            merged = []
            for a_, b_ in win:
                if merged and a_ <= merged[-1][1] + 1:
                    merged[-1][1] = max(merged[-1][1], b_)
                else:
                    merged.append([a_, b_])
            view = []
            for row in timeline.get(att, []):
                if row['role'] not in BAND_ROLES:
                    view.append(row); continue
                a_ = row['start'] if row.get('start') is not None else start
                b_ = row['end'] if row.get('end') is not None else p_end
                for x0, x1 in outside(a_, b_, merged):
                    if (x0, x1) == (a_, b_):
                        view.append(row)
                    else:
                        view.append({**row, 'start': x0, 'end': None if (x1 == b_ and row.get('end') is None) else x1})
            attributes_empire[att] = view + ers
        # phases and scores
        ph_rows, ph_index, phase_grades = [], [], []
        for ph in sorted(phases[pid], key=lambda x: (int(x['start']), x['phase_id'])):
            sc, how = phase_score(ph)
            g = rat.get(ph['phase_id'])
            if g:
                phase_grades.append(g)
            ph_rows.append(slim({'id': ph['phase_id'], 'name_en': ph['name_en'], 'name_zh': ph['name_zh'],
                                 'start': int(ph['start']), 'end': yr(ph['end']), 'score': sc, 'score_source': how,
                                 'grades': {d: g[d] for d in DIMS} if g else None,
                                 'why': why_of(ph['phase_id'], g, age_at(pid, yr(ph['end']) or present)) if g else None,
                                 'measures': measures_of(ph['phase_id']),
                                 'marked_by': marked_by(pid, 'phase', int(ph['start'])),          # v1.8: stored boundary event
                                 'flags': flags_in(pid, int(ph['start']), yr(ph['end']) or present),   # v1.9
                                 'note_en': ph['note_en'], 'note_zh': ph['note_zh']}))
            ph_index.append([int(ph['start']), yr(ph['end']), sc])
        if phase_grades:          # §9.2 envelope over graded phases
            grades = {d: VG[max(GV[g[d]] for g in phase_grades)] for d in DIMS}
            grade_basis = 'phases'
        else:
            pr = rat.get(pid)
            grades = {d: pr[d] for d in DIMS} if pr else None
            grade_basis = 'legacy' if pr else None
        overall = score(grades) if grades else None
        peak = max((x['score'] for x in ph_rows if x.get('score') is not None), default=None)
        m = polity_measures(pid) or {}
        lab_en, lab_zh = label(p, 'en'), label(p, 'zh')
        countries = p['present_day_codes'].split(';') if p['present_day_codes'] else []

        index.append(slim({
            'id': pid, 'en': lab_en, 'zh': lab_zh, 'start': start, 'end': end, 'duration': duration,
            'qen': p['qualifier_en'], 'qzh': p['qualifier_zh'],          # S387: the site shows the qualifier faded beside the name
            'region': p['region_id'], 'countries': countries, 'tier': p['evidence_tier'],
            'lineage': p['lineage_id'],
            'unions': sorted({m['union_id'] for m in memberships[pid]}) or None,
            **{k: primary.get(k) for k in ATTRS},
            'area': m.get('area_kkm2'), 'pop': m.get('population_m'),
            'grades': grades, 'overall': overall, 'peak': peak,
            'phases': ph_index,
            'flag': next((image_of(r['commons_file']) for r in flags_of[pid] if r['is_primary'] == 'true'), None),   # v1.9
            'flags': [[int(r['start']), yr(r['end']), image_of(r['commons_file'])] for r in flags_of[pid]] or None,
        }))

        used_sources = {s for rows in (sp, attrs[pid], rulers[pid], names[pid], memberships[pid],
                                       [ev[x['event_id']] for x in pol_links[pid]], flags_of[pid]) for r in rows for s in r.get('source', '').split(';') if s}
        for sc in [pid] + [ph['phase_id'] for ph in phases[pid]]:            # v1.7: per-value measure sources
            if sc in meas:
                used_sources |= {s for c in ('area_source', 'population_source') for s in meas[sc][c].split(';') if s}
        record = slim({
            'id': pid, 'label_en': lab_en, 'label_zh': lab_zh,
            'name_en': p['name_en'], 'name_zh': p['name_zh'], 'qualifier_en': p['qualifier_en'], 'qualifier_zh': p['qualifier_zh'],
            'start': start, 'end': end, 'duration': duration, 'present_year': present if end is None else None,
            'spans': [slim({'start': int(s['start']), 'end': yr(s['end']), 'start_precision': s['start_precision'],
                            'end_precision': s['end_precision'], 'certainty': s['certainty'], 'source': s['source'],
                            'note_en': s['note_en'], 'note_zh': s['note_zh']}) for s in sp],
            'region': p['region_id'], 'countries': countries,
            'founder_en': p['founder_en'], 'founder_zh': p['founder_zh'], 'evidence_tier': p['evidence_tier'],
            'wikidata': p['wikidata'], 'enwiki': p['enwiki'],                        # v1.11 (S84)
            'note_en': p['note_en'], 'note_zh': p['note_zh'], 'note_place': p['note_place'],   # v1.26 (S520 D4)
            'lineage': slim({'id': p['lineage_id'], 'name_en': lineages[p['lineage_id']]['name_en'],
                             'name_zh': lineages[p['lineage_id']]['name_zh'],
                             'note_en': lineages[p['lineage_id']]['note_en'], 'note_zh': lineages[p['lineage_id']]['note_zh'],
                             'members': sorted(lineage_members[p['lineage_id']],
                                               key=lambda x: int(sorted(spans[x], key=lambda s: int(s['span_no']))[0]['start']))})
                       if p['lineage_id'] in lineages else None,
            'unions': [slim({'id': uid, 'name_en': union_rows[uid]['name_en'], 'name_zh': union_rows[uid]['name_zh'],
                             'note_en': union_rows[uid]['note_en'], 'note_zh': union_rows[uid]['note_zh'],
                             'start': unions_out[uid]['start'], 'end': unions_out[uid].get('end'),
                             'ranges': [slim({'start': int(m['start']), 'end': yr(m['end']), 'note_en': m['note_en'],
                                              'note_zh': m['note_zh']}) for m in memberships[pid] if m['union_id'] == uid],
                             'partners': [member_json(x) for x in union_members[uid] if x['polity_id'] != pid]})
                       for uid in dict.fromkeys(m['union_id'] for m in memberships[pid])] or None,
            'primary': primary,
            'attributes': dict(timeline),
            'attributes_empire': attributes_empire or None,             # v1.34 (S545)
            'measures': m or None,
            'rating': slim({'overall': overall, 'peak_phase_score': peak, 'grades': grades, 'basis': grade_basis,
                            'legacy': slim({k: rat[pid][k] for k in ('method', 'rubric_version')}) if pid in rat else None}),
            'phases': ph_rows,
            'rulers': [slim({'id': r['ruler_id'], 'role': r['role'], 'title': r['title_id'], 'name_en': r['name_en'],
                             'name_zh': r['name_zh'], 'alt_name_en': r.get('alt_name_en', ''), 'alt_name_zh': r.get('alt_name_zh', ''),
                             'start': yr(r['start']), 'end': yr(r['end']),
                             'start_precision': r['start_precision'], 'end_precision': r['end_precision'],
                             'acting': r['is_acting'] == 'true', 'certainty': r['certainty'], 'source': r['source'],
                             'note_en': r['note_en'], 'note_zh': r['note_zh'],      # the remark (S448)
                             'source_note_en': r.get('source_note_en', ''), 'source_note_zh': r.get('source_note_zh', '')})
                       for r in ruler_order(rulers[pid])],
            'names': [slim({'type': r['name_type'], 'name_en': r['name_en'], 'name_zh': r['name_zh'], 'start': yr(r['start']),
                            'end': yr(r['end']), 'source': r['source'], 'note_en': r['note_en'], 'note_zh': r['note_zh']})
                      for r in names[pid]],
            'relations': [slim({'type': r['type'], 'to': r['to_id'], 'start': yr(r['start']), 'end': yr(r['end']),
                                'certainty': r['certainty'], 'note_en': r['note_en'], 'note_zh': r['note_zh']}) for r in rel_out[pid]]
                         + [slim({'type': r['type'], 'from': r['from_id'], 'start': yr(r['start']), 'end': yr(r['end']),
                                  'certainty': r['certainty'], 'note_en': r['note_en'], 'note_zh': r['note_zh']}) for r in rel_in[pid]],
            'timeline': timeline_of(pid),
            'flags': [flag_json(r) for r in flags_of[pid]] or None,                  # v1.9 (S79; standards §7c)
            'cliopatria': [slim({'name': r['cliopatria_name'], 'relation': r['relation'], 'wikidata': r['wikidata'],
                                 'release': r['release'], 'draw': r['draw'], 'hatch': r['hatch_years'] or None}) for r in crosswalk[pid]] or None,   # v1.10 (S82); draw v1.28 (S525); hatch v1.30 (S529)
            'sources': {s: slim(sources[s]) for s in sorted(used_sources) if s in sources},
            'map': (R_maps.page(pid) or None) if R_maps else None,        # S528 (5f): key years, shape areas and names for the Map tab
        })
        with open(os.path.join(pdir, f'{pid}.json'), 'w', encoding='utf-8', newline='\n') as f:
            json.dump(record, f, ensure_ascii=False, separators=(',', ':'))

    def dump(name, obj):
        with open(os.path.join(out, name), 'w', encoding='utf-8', newline='\n') as f:
            json.dump(obj, f, ensure_ascii=False, separators=(',', ':'))
    # ---------- Stage 4 (S386): lineages.json and years.json for the site ----------
    first_start = {q: min(int(s['start']) for s in spans[q]) for q in pol}
    dump('lineages.json', {lid: slim({'name_en': l['name_en'], 'name_zh': l['name_zh'], 'note_en': l['note_en'],
                                      'note_zh': l['note_zh'],
                                      'members': sorted(lineage_members[lid], key=lambda x: first_start[x])})
                           for lid, l in lineages.items()})
    ROLE_CODE = {r: i for i, r in enumerate(ROLE_ORDER)}
    REL_RANK = {r: i for i, r in enumerate(('official', 'majority', 'predominant', 'major', 'ruling'))}
    def gstr(g):
        return ''.join(g[d] for d in DIMS)
    years = {}
    for q in pol:
        rows = {}
        rows['s'] = [[int(s['start']), yr(s['end'])] for s in sorted(spans[q], key=lambda s: int(s['span_no']))]
        rows['n'] = [[yr(r['start']), yr(r['end']), r['name_en'], r['name_zh']] for r in names[q]
                     if r['name_type'] in ('official', 'conventional') and r['start']]
        phs = []
        for ph in sorted(phases[q], key=lambda x: (int(x['start']), x['phase_id'])):
            g = rat.get(ph['phase_id'])
            gg = {d: g[d] for d in DIMS} if g and all(g[d] for d in DIMS) else None
            sc = score(gg) if gg else num(ph['legacy_score'])
            mm = meas.get(ph['phase_id']) or {}        # S556 (redesign R3): the phase's area (thousand km²) and population (millions)
            phs.append([int(ph['start']), yr(ph['end']), sc, gstr(gg) if gg else '', ph['name_en'], ph['name_zh'],
                        num(mm.get('area_kkm2')), num(mm.get('population_m'))])
        rows['p'] = phs
        rows['r'] = [[yr(r['start']), yr(r['end']), ROLE_CODE.get(r['role'], 9), r['title_id'], r['name_en'], r['name_zh']]
                     + ([1] if r['is_acting'] == 'true' else []) for r in ruler_order(rulers[q])]
        rows['g'] = [[yr(r['start']), yr(r['end']), r['value_id']] for r in attrs[q] if r['attribute'] == 'government_type']
        # S557: a capital row that is not the seat ends with its rank (1 official, 2 secondary, 3 centre, 4 other), so the Year map
        # pins the seat (Qing after 1644: Beijing, not the secondary capital Mukden) and the lists name seat and official capital
        rows['c'] = [[yr(r['start']), yr(r['end']), r['value_id']] + ([CAP_RANK.get(r['role'], 4)] if CAP_RANK.get(r['role'], 4) else [])
                     for r in attrs[q] if r['attribute'] == 'capital']
        # S527 (5e): the leading religion for the Year map's "Colour by religion"; rank 0 official … 4 ruling (minor/small left out)
        rows['l'] = [[yr(r['start']), yr(r['end']), r['value_id'], REL_RANK[r['role']]] for r in attrs[q]
                     if r['attribute'] == 'religion' and r['role'] in REL_RANK and r['scope'] != 'empire']
        rows['v'] = [[yr(r['start']), yr(r['end']), r['type'], r['to_id']] for r in rel_out[q]
                     if r['type'] in ('vassal_of', 'member_of')]
        rows['u'] = [[int(m['start']), yr(m['end']), m['union_id']] for m in memberships[q]]
        years[q] = {k: v_ for k, v_ in rows.items() if v_}
    dump('retired.json', {r['id']: r['replaced_by'] for r in D['retired_ids'] if r['id'].startswith('P') and r['replaced_by']})
    dump('years.json', {'roles': ROLE_ORDER, 'dims': list(DIMS), 'polities': years})
    dump('index.json', index)
    # ---------- search.json, search_rulers.json (S555, redesign R2): the search palette's index ----------
    # search.json: every other name of a polity (both languages) and the classification terms in use; loaded when the palette
    # or the Overview table's name filter is first used. search_rulers.json: every ruler row, loaded when the palette first opens.
    pos = {p_['id']: i for i, p_ in enumerate(index)}
    other_names = {}
    for p_ in index:
        seen, alt = {p_['en'], p_['zh'], ''}, []
        for r in names[p_['id']]:
            for k in ('name_en', 'name_zh'):
                if r[k] not in seen:
                    seen.add(r[k]); alt.append(r[k])
        if alt:
            other_names[p_['id']] = alt
    TERM_VOCAB = {'language': 'languages', 'religion': 'religions', 'ethnic_group': 'ethnic_groups', 'government_type': 'government_types'}
    term_polities = collections.defaultdict(set)
    for r in D['polity_attributes']:
        if r['attribute'] in TERM_VOCAB and r['polity_id'] in pol and r['scope'] != 'empire':
            term_polities[(r['attribute'], r['value_id'])].add(r['polity_id'])
    terms_out = [[tid, vocab[TERM_VOCAB[a_]][tid]['en'], vocab[TERM_VOCAB[a_]][tid].get('zh', ''), a_, len(ps)]
                 for (a_, tid), ps in sorted(term_polities.items()) if tid in vocab[TERM_VOCAB[a_]]]
    dump('search.json', {'names': other_names, 'terms': terms_out})
    title_pos, ruler_rows = {}, []
    for p_ in index:
        for r in ruler_order(rulers[p_['id']]):
            if not r['name_en']:
                continue
            row = [r['name_en'], r['name_zh'], pos[p_['id']], yr(r['start']), yr(r['end']), title_pos.setdefault(r['title_id'], len(title_pos))]
            alt = ' / '.join(x for x in (r['alt_name_en'], r['alt_name_zh']) if x)
            ruler_rows.append(row + ([alt] if alt else []))
    dump('search_rulers.json', {'n': len(index),
                                'titles': [[(vocab['titles'].get(k) or {}).get('en', ''), (vocab['titles'].get(k) or {}).get('zh', '')]
                                           for k in sorted(title_pos, key=title_pos.get)],
                                'rulers': ruler_rows})
    dump('vocab.json', vocab)
    dump('unions.json', unions_out)
    admins = {a_['admin_id']: slim({'name_en': a_['name_en'], 'name_zh': a_['name_zh'], 'type': a_['type'], 'start': int(a_['start']),
                                    'end': yr(a_['end']), 'start_precision': a_['start_precision'], 'end_precision': a_['end_precision'],
                                    'admin': [q for q in a_['admin_polity_ids'].split(';') if q], 'counted_to': a_['admin_polity_ids'].split(';')[0] or None
                                    if a_['type'] in ADMIN_COUNTED else None, 'native': a_['native_polity_id'],
                                    'countries': a_['present_day_codes'].split(';') if a_['present_day_codes'] else None,
                                    'wikidata': a_['wikidata'], 'certainty': a_['certainty'], 'source': a_['source'],
                                    'note_en': a_['note_en'], 'note_zh': a_['note_zh']}) for a_ in D['administrations']}
    dump('administrations.json', admins)        # v1.7 (S73): non-polity territories for the Stage 6 map layer
    dump('events.json', events_out)
    # ---------- exclusions.json (schema v1.10; S81 D3): screened-out candidates + polities removed since Stage 2 ----------
    removed_label = {}
    for logp in changelog.parts(repo):            # the log in parts from S449 (schema v1.22)
        for r in changelog.read_part(logp):
            if r['op'] == 'remove_polity' and ' removed.' in r['detail']:
                removed_label[r['ids']] = r['detail'].split(' removed.')[0]
    excl = [slim({'id': x['exclusion_id'], 'name_en': x['name_en'], 'name_zh': x['name_zh'], 'start': int(x['start']),
                  'end': yr(x['end']), 'start_precision': x['start_precision'], 'end_precision': x['end_precision'],
                  'region': x['region_id'], 'outcome': x['outcome'], 'related': x['related_polity_id'],
                  'reason_en': x['reason_en'], 'reason_zh': x['reason_zh'], 'source': x['source']}) for x in D['exclusions']]
    excl += [slim({'id': r['id'], 'name_en': removed_label.get(r['id'], ''), 'outcome': 'removed', 'reason_en': r['reason_en'],
                   'reason_zh': r['reason_zh'], 'session': r['session']})
             for r in D['retired_ids'] if r['id'].startswith('P') and not r['replaced_by']]
    dump('exclusions.json', excl)
    # ---------- attributes.json (schema v1.33, S540; S538 D9 a): term -> polity rows, for the Explore blocks ----------
    EXPLORE_ATTRS = ('language', 'religion', 'ethnic_group', 'government_type')
    attr_out = {a_: collections.defaultdict(list) for a_ in EXPLORE_ATTRS}
    for r in sorted(D['polity_attributes'], key=lambda r: (r['polity_id'], int(r['start'] or -99999), r['value_id'], r['role'])):
        if r['attribute'] in attr_out and r['polity_id'] in pol and r['scope'] != 'empire':     # home rows only (v1.34)
            attr_out[r['attribute']][r['value_id']].append([r['polity_id'], r['role'], yr(r['start']), yr(r['end']),
                                                            1 if r['is_primary'] == 'true' else 0])
    dump('attributes.json', {a_: dict(v) for a_, v in attr_out.items()})
    dump('media.json', media_out)               # v1.9 (S79): flag images and their credits             # v1.8 (S77): stored events with their polity links
    # ---------- maps.json (v1.27, S524, Stage 5b): map mode per polity and year from geo/ (built by build_maps.py) ----------
    n_maps = 0
    if R_maps:
        mj = R_maps.json()
        dump('maps.json', mj)
        n_maps = sum(1 for p in mj['polities'].values() if any(s[2] in 'fn' for s in p['s']))
    import explore_home                         # S547: home.json, the figures behind the Explore home's pictures
    explore_home.write(out, os.path.dirname(HERE), present)
    meta = {'built': datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'), 'present_year': present,
            'site_version': SITE_VERSION, 'schema_version': SCHEMA_VERSION, 'standards_version': STANDARDS_VERSION, 'rubric_version': RUBRIC_VERSION,
            'facts_checked_to': FACTS_CHECKED_TO,
            'counts': {'polities': len(pol), 'phases': len(D['phases']), 'rulers': len(D['rulers']),
                                                                         'unions': len(union_rows), 'administrations': len(admins),
                                                                         'events': len(events_out), 'flags': len(D['flags']),
                                                                         'flag_images': len(media_out),
                                                                         'exclusions': len(excl),   # S542: the removed polities too, as Explore's Not included page lists them
                                                                         'crosswalk_cliopatria': len(D['crosswalk_cliopatria']),
                                                                         'mapped_polities': n_maps}}
    dump('meta.json', meta)
    size = sum(os.path.getsize(os.path.join(r, f)) for r, _, fs in os.walk(out) for f in fs)
    print(f'Built {out}: index.json ({len(index)} polities), unions.json ({len(union_rows)}), vocab.json, meta.json, {len(pol)} polity files; '
          f'{size / 1e6:.1f} MB in total')

if __name__ == '__main__':
    main()
