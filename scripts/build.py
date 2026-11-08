"""Build the website data from the canonical CSVs (schema v1.5, §5).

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
    polity/P00001.json   everything about one polity (spans, attributes, phases, ratings, rulers, relations, names, lineage, unions)
All computed values (start/end, durations, phase scores, Overall, peak phase score) exist only here, never in the CSVs.
"""
import argparse, csv, collections, datetime, json, os, shutil, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
SCHEMA_VERSION, STANDARDS_VERSION = '1.5', '1.15'
DIMS = ('dur', 'area', 'pop', 'econ', 'mil', 'cult', 'tech', 'gov', 'soc')
WEIGHT = dict(dur=1, area=2, pop=2, econ=3, mil=3, cult=3, tech=3, gov=2, soc=1)
GV = {'S': 5, 'A': 4, 'B': 3, 'C': 2, 'D': 1}
VG = {v: k for k, v in GV.items()}
ATTRS = ('ethnic_group', 'language', 'religion', 'capital', 'government_type')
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
                                                    'rulers', 'polity_names', 'relations', 'lineages', 'unions', 'union_members', 'sources')}
    vocab_files = ('regions', 'countries', 'ethnic_groups', 'languages', 'religions', 'places', 'government_types', 'titles')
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
        return slim({'area_kkm2': num(m['area_kkm2']), 'area_year': yr(m['area_year']), 'population_m': num(m['population_m']),
                     'population_year': yr(m['population_year']), 'certainty': m['certainty'], 'source': m['source']}) if m else None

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

    os.makedirs(out, exist_ok=True)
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
        for r in attrs[pid]:
            row = slim({'value': r['value_id'], 'role': r['role'], 'start': yr(r['start']), 'end': yr(r['end']),
                        'primary': r['is_primary'] == 'true', 'certainty': r['certainty'], 'source': r['source'],
                        'note_en': r['note_en'], 'note_zh': r['note_zh']})
            timeline[r['attribute']].append(row)
            if r['is_primary'] == 'true':
                primary[r['attribute']] = r['value_id']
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
                                 'measures': measures_of(ph['phase_id']),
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
        m = measures_of(pid) or {}
        lab_en, lab_zh = label(p, 'en'), label(p, 'zh')
        countries = p['present_day_codes'].split(';') if p['present_day_codes'] else []

        index.append(slim({
            'id': pid, 'en': lab_en, 'zh': lab_zh, 'start': start, 'end': end, 'duration': duration,
            'region': p['region_id'], 'region2': p['region2_id'], 'countries': countries, 'tier': p['evidence_tier'],
            'lineage': p['lineage_id'],
            'unions': sorted({m['union_id'] for m in memberships[pid]}) or None,
            **{k: primary.get(k) for k in ATTRS},
            'area': m.get('area_kkm2'), 'pop': m.get('population_m'),
            'grades': grades, 'overall': overall, 'peak': peak,
            'phases': ph_index,
        }))

        used_sources = {s for rows in (sp, attrs[pid], rulers[pid], names[pid], memberships[pid]) for r in rows for s in r.get('source', '').split(';') if s}
        record = slim({
            'id': pid, 'label_en': lab_en, 'label_zh': lab_zh,
            'name_en': p['name_en'], 'name_zh': p['name_zh'], 'qualifier_en': p['qualifier_en'], 'qualifier_zh': p['qualifier_zh'],
            'start': start, 'end': end, 'duration': duration, 'present_year': present if end is None else None,
            'spans': [slim({'start': int(s['start']), 'end': yr(s['end']), 'start_precision': s['start_precision'],
                            'end_precision': s['end_precision'], 'certainty': s['certainty'], 'source': s['source'],
                            'note_en': s['note_en'], 'note_zh': s['note_zh']}) for s in sp],
            'region': p['region_id'], 'region2': p['region2_id'], 'countries': countries,
            'founder_en': p['founder_en'], 'founder_zh': p['founder_zh'], 'evidence_tier': p['evidence_tier'],
            'note_en': p['note_en'], 'note_zh': p['note_zh'],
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
            'measures': m or None,
            'rating': slim({'overall': overall, 'peak_phase_score': peak, 'grades': grades, 'basis': grade_basis,
                            'legacy': slim({k: rat[pid][k] for k in ('method', 'rubric_version')}) if pid in rat else None}),
            'phases': ph_rows,
            'rulers': [slim({'id': r['ruler_id'], 'role': r['role'], 'title': r['title_id'], 'name_en': r['name_en'],
                             'name_zh': r['name_zh'], 'alt_name_en': r.get('alt_name_en', ''), 'alt_name_zh': r.get('alt_name_zh', ''),
                             'start': yr(r['start']), 'end': yr(r['end']),
                             'start_precision': r['start_precision'], 'end_precision': r['end_precision'],
                             'acting': r['is_acting'] == 'true', 'certainty': r['certainty'], 'source': r['source'],
                             'note_en': r['note_en'], 'note_zh': r['note_zh']}) for r in ruler_order(rulers[pid])],
            'names': [slim({'type': r['name_type'], 'name_en': r['name_en'], 'name_zh': r['name_zh'], 'start': yr(r['start']),
                            'end': yr(r['end']), 'source': r['source'], 'note_en': r['note_en'], 'note_zh': r['note_zh']})
                      for r in names[pid]],
            'relations': [slim({'type': r['type'], 'to': r['to_id'], 'start': yr(r['start']), 'end': yr(r['end']),
                                'certainty': r['certainty'], 'note_en': r['note_en'], 'note_zh': r['note_zh']}) for r in rel_out[pid]]
                         + [slim({'type': r['type'], 'from': r['from_id'], 'start': yr(r['start']), 'end': yr(r['end']),
                                  'certainty': r['certainty'], 'note_en': r['note_en'], 'note_zh': r['note_zh']}) for r in rel_in[pid]],
            'sources': {s: slim(sources[s]) for s in sorted(used_sources) if s in sources},
        })
        with open(os.path.join(pdir, f'{pid}.json'), 'w', encoding='utf-8', newline='\n') as f:
            json.dump(record, f, ensure_ascii=False, separators=(',', ':'))

    def dump(name, obj):
        with open(os.path.join(out, name), 'w', encoding='utf-8', newline='\n') as f:
            json.dump(obj, f, ensure_ascii=False, separators=(',', ':'))
    dump('index.json', index)
    dump('vocab.json', vocab)
    dump('unions.json', unions_out)
    meta = {'built': datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'), 'present_year': present,
            'schema_version': SCHEMA_VERSION, 'standards_version': STANDARDS_VERSION,
            'counts': {'polities': len(pol), 'phases': len(D['phases']), 'rulers': len(D['rulers']),
                                                                         'unions': len(union_rows)}}
    dump('meta.json', meta)
    size = sum(os.path.getsize(os.path.join(r, f)) for r, _, fs in os.walk(out) for f in fs)
    print(f'Built {out}: index.json ({len(index)} polities), unions.json ({len(union_rows)}), vocab.json, meta.json, {len(pol)} polity files; '
          f'{size / 1e6:.1f} MB in total')

if __name__ == '__main__':
    main()
