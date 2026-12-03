"""Make review sheets: Stage 2 regional pass (one row per polity) or, with --stage3, the Stage 3 sheets (S83 D5).

Stage 3 (schema v1.11; regenerate at any time: hand-filled columns are kept):
    python scripts/review_sheet.py --stage3 G01                         # -> ../notes/review/S3-G01-polities.csv, S3-G01-phases.csv
    python scripts/review_sheet.py --stage3 G01 --assign S3-G01-B1:P00009,P00019
  Kept on regeneration (matched by polity_id / phase_id): batch, legacy_grades, xuhui_check, xuhui_note. A phase created by
  re-phasing takes the legacy grades of the old phase it overlaps most (same polity), so the "two steps from legacy" flag works.
  Legacy data has one polity-level ratings row and no phase rows: on first generation every phase takes those grades.
  Independent date check (S85, standards v1.34 §10 S6): Cliopatria years of the matching entities (crosswalk rows with
  relation `same`, else the A7 screen's matches) against our first start and last end; differences over 25 years are listed
  in `date_check`; `seshat_ids` lists the Seshat polities Cliopatria links to (for the Seshat check in the batch).
  Grade flags (S83 D4): S grades; anchor phases; (S87 D9) two or more steps between the polity's new envelope and its
  legacy envelope in the six qualitative dimensions, on the polity sheet (`envelope`, `legacy_envelope`, `envelope_flags`); Area or
  Population within 10% of a band limit; justifications that fall back to "Limited evidence" (rubric G5).
  Flag check (S100a): `flag_check` = result of the batch's §7c check (recorded / none / open) from the hand-kept record
  ../notes/review/S3-<group>-flag-check.csv (one row per polity checked); empty = not yet checked.
  Batch sizing (S88): `phases_est` (estimated phases after re-phasing; see phases_est()), `rulers`, `rulers_sourced`.

Stage 2 usage (from the repo root):
    python scripts/review_sheet.py --list                 # the region groups and their sizes
    python scripts/review_sheet.py G01                    # East Asia -> ../notes/review/G01-east-asia.csv
    python scripts/review_sheet.py reg.west_asia          # a single region
Output: CSV with a BOM (opens cleanly in Excel), written outside repo/ by default (--out to change).

Left part = current data, plus checks computed here:
  first/last ruler vs the span (A.7; the agreed date check for rulers), rulers outside the spans,
  candidate predecessors/successors (end/start within 5 years and sharing a present-day country or the Chinese name),
  existing relations and lineage.
Right part = empty proposal columns, filled in during the pass and approved by Xuhui before anything is applied.
Standard library only.
"""
import argparse, csv, collections, datetime, os, re, sys

GROUPS = {
    'G01': ('east-asia', ['reg.east_asia']),
    'G02': ('southeast-central-north-asia', ['reg.southeast_asia', 'reg.central_asia', 'reg.north_asia']),
    'G03': ('south-asia', ['reg.south_asia']),
    'G04': ('west-asia', ['reg.west_asia']),
    'G05': ('north-east-africa', ['reg.north_africa', 'reg.east_africa']),
    'G06': ('west-central-southern-africa', ['reg.west_africa', 'reg.central_africa', 'reg.south_africa']),
    'G07': ('south-europe', ['reg.south_europe']),
    'G08': ('west-north-central-europe', ['reg.west_europe', 'reg.north_europe', 'reg.central_europe']),
    'G09': ('east-europe-americas', ['reg.east_europe', 'reg.north_america', 'reg.central_america', 'reg.caribbean',
                                     'reg.south_america']),
    'G10': ('oceania', ['reg.australia', 'reg.melanesia', 'reg.micronesia', 'reg.polynesia']),
}
# Stage 3 groups (Xuhui, 2026-11-11, S128): twenty groups, numbered independently of Stage 2. The Stage 2 mode keeps GROUPS,
# whose sheets (notes/review/Gxx-*.csv) are never regenerated; Stage 2 reports and older notes use that numbering.
STAGE3_GROUPS = {
    'G01': ('east-asia', ['reg.east_asia']),
    'G02': ('southeast-asia', ['reg.southeast_asia']),
    'G03': ('oceania', ['reg.australia', 'reg.melanesia', 'reg.micronesia', 'reg.polynesia']),
    'G04': ('south-asia', ['reg.south_asia']),
    'G05': ('central-north-asia', ['reg.central_asia', 'reg.north_asia']),
    'G06': ('west-asia', ['reg.west_asia']),
    'G07': ('east-europe', ['reg.east_europe']),
    'G08': ('north-europe', ['reg.north_europe']),
    'G09': ('central-europe', ['reg.central_europe']),
    'G10': ('west-europe', ['reg.west_europe']),
    'G11': ('south-europe', ['reg.south_europe']),
    'G12': ('north-africa', ['reg.north_africa']),
    'G13': ('west-africa', ['reg.west_africa']),
    'G14': ('central-africa', ['reg.central_africa']),
    'G15': ('east-africa', ['reg.east_africa']),
    'G16': ('south-africa', ['reg.south_africa']),
    'G17': ('south-america', ['reg.south_america']),
    'G18': ('caribbean', ['reg.caribbean']),
    'G19': ('central-america', ['reg.central_america']),
    'G20': ('north-america', ['reg.north_america']),
}
NEAR = 5          # years between one polity's end and another's start to suggest a link
FIT = 2           # years of slack before a first/last-ruler mismatch is flagged
GAP = 3           # years without any ruler inside a span that are flagged as a possible interruption (S14)
PROPOSAL = ['decision', 'start_new', 'end_new', 'start_precision', 'end_precision', 'certainty', 'source',
            'region_new', 'codes_new', 'tier_new', 'relations_new', 'lineage_new', 'names_new', 'rulers_action', 'comment']


def phases_est(p, sp, ph, present):
    """S88 batch-sizing estimate of the phase count after re-phasing (standards §1a), calibrated on the S87 pilot
    (23 -> 40 phases; estimate 41). Already re-phased (any phase graded under rubric v2): the current count. Tier A: one
    phase per ~110 years of span time plus one per span after a gap, never fewer than now and never under 10 years a phase
    (Ph5). Tier B/C: the current count (Ph5 allows a single phase). A planning figure only, not a rule."""
    cur = len(ph)
    if any(r['grades'] and r['method'] not in ('', 'legacy') and r['rubric'].startswith('2') for r in ph):
        return cur
    if p['evidence_tier'] != 'A':
        return cur
    d = sum(_yr(s['end'], present) - int(s['start']) for s in sp)
    extra = len(sp) - 1
    return max(cur, min(-(-d // 110) + extra, max(1, d // 10) + extra))


def load(repo, name):
    with open(os.path.join(repo, 'data', name + '.csv'), encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('target', nargs='?', help='group (G01…G10) or region id (reg.…)')
    ap.add_argument('--repo', default='.')
    ap.add_argument('--out', default=None, help='output folder (default ../notes/review)')
    ap.add_argument('--list', action='store_true')
    ap.add_argument('--stage3', action='store_true', help='Stage 3 sheets (polities + phases)')
    ap.add_argument('--assign', action='append', default=[], help='BATCH:P00001,P00002 (Stage 3)')
    a = ap.parse_args()
    if a.stage3:
        return stage3(a)
    today = datetime.date.today().year
    P = load(a.repo, 'polities')
    S = collections.defaultdict(list)
    for s in load(a.repo, 'spans'):
        S[s['polity_id']].append(s)
    for v in S.values():
        v.sort(key=lambda s: int(s['span_no']))
    if a.list or not a.target:
        cnt = collections.Counter(p['region_id'] for p in P)
        for g, (slug, regs) in GROUPS.items():
            print(f'{g} {slug:<30} {sum(cnt[r] for r in regs):>4}  ' + ', '.join(f'{r[4:]} {cnt[r]}' for r in regs))
        return
    if a.target in GROUPS:
        slug, regs = GROUPS[a.target]; fname = f'{a.target}-{slug}.csv'
    elif a.target.startswith('reg.'):
        regs = [a.target]; fname = a.target[4:].replace('_', '-') + '.csv'
    else:
        sys.exit('target must be G01…G10 or a region id')

    R = collections.defaultdict(list)
    for r in load(a.repo, 'rulers'):
        R[r['polity_id']].append(r)
    PH = collections.Counter(r['polity_id'] for r in load(a.repo, 'phases'))
    rel = collections.defaultdict(list)
    for r in load(a.repo, 'relations'):
        rel[r['from_id']].append(f'{r["type"]} → {r["to_id"]}')
        rel[r['to_id']].append(f'{r["from_id"]} {r["type"]} →')
    lin = {r['lineage_id']: r['name_en'] for r in load(a.repo, 'lineages')}
    un = {r['union_id']: r['name_en'] for r in load(a.repo, 'unions')}      # schema v1.5
    unions = collections.defaultdict(list)
    for r in load(a.repo, 'union_members'):
        unions[r['polity_id']].append(f'{r["union_id"]} {un.get(r["union_id"], "")} {r["start"]}–{r["end"] or "present"}')
    names = collections.defaultdict(list)
    for r in load(a.repo, 'polity_names'):
        names[r['polity_id']].append(f'{r["name_type"]}: {r["name_en"]} / {r["name_zh"]}')
    end = lambda e: today if not e else int(e)
    label = {p['polity_id']: p['name_en'] + (f' ({p["qualifier_en"]})' if p['qualifier_en'] else '') for p in P}
    first = {pid: int(v[0]['start']) for pid, v in S.items()}
    last = {pid: v[-1]['end'] for pid, v in S.items()}
    codes = {p['polity_id']: set(p['present_day_codes'].split(';')) for p in P}
    zh = {p['polity_id']: p['name_zh'] for p in P}

    def candidates(pid, direction):
        out = []
        for q in P:
            o = q['polity_id']
            if o == pid:
                continue
            if direction == 'pred':
                if not last[o]:
                    continue
                gap = first[pid] - int(last[o])          # years from o's end to pid's start
            else:
                if not last[pid]:
                    continue
                gap = first[o] - int(last[pid])          # years from pid's end to o's start
            if abs(gap) > NEAR:
                continue
            same_zh, shared = zh[o] == zh[pid], len(codes[o] & codes[pid])
            if same_zh or shared:
                out.append((not same_zh, -shared, abs(gap), o, gap))
        out.sort()
        return '; '.join(f'{o} {label[o]} (gap {g:+d})' for *_, o, g in out[:3])

    def ruler_gaps(sp, rs):
        """Stretches of >= GAP years inside a span covered by no ruler row: candidate interruptions (occupation,
        deposition) or simply missing rulers. Uses every role."""
        out = []
        is_open = bool(sp) and not sp[-1]['end']       # empty ruler end = in office now, for a polity that still exists
        cov = sorted((int(r['start']) if r['start'] else int(r['end']),
                      end(r['end']) if r['end'] else (end('') if is_open else int(r['start']))) for r in rs)
        for s_ in sp:
            a, b = int(s_['start']), end(s_['end'])
            cur = a
            for x, y in cov:
                if y < cur or x > b:
                    continue
                if x - cur >= GAP:
                    out.append(f'{cur}–{x}')
                cur = max(cur, y)
            if b - cur >= GAP and rs:
                out.append(f'{cur}–{b}')
        return '; '.join(out)

    rows = []
    for p in sorted((p for p in P if p['region_id'] in regs), key=lambda p: (regs.index(p['region_id']), first[p['polity_id']])):
        pid = p['polity_id']
        sp = S[pid]
        spans_txt = '; '.join(f'{s["start"]}–{s["end"] or "present"}' for s in sp)
        prec = '; '.join(f'{s["start_precision"] or "exact"}/{s["end_precision"] or "exact"}' for s in sp)
        rs = R[pid]
        flags, oos = [], []
        if rs:
            starts = [int(r['start']) for r in rs if r['start']]
            ends = [end(r['end']) for r in rs if r['end'] or r['start']]
            f0, l0 = (min(starts) if starts else None), (max(ends) if ends else None)
            fr = min((r for r in rs if r['start']), key=lambda r: int(r['start']), default=None)
            lr = max(rs, key=lambda r: end(r['end']) if (r['end'] or r['start']) else -10**9)
            if f0 is not None and abs(f0 - first[pid]) > FIT:
                flags.append(f'first ruler {f0} vs start {first[pid]}')
            if l0 is not None and abs(l0 - end(last[pid])) > FIT:
                flags.append(f'last ruler {l0} vs end {last[pid] or "present"}')
            sp_r = [(int(s['start']), end(s['end'])) for s in sp]
            for r in rs:
                a_ = int(r['start']) if r['start'] else int(r['end'])
                b_ = end(r['end']) if r['end'] else a_
                if not any(s <= a_ and b_ <= e for s, e in sp_r):
                    oos.append(f'{r["ruler_id"]} {r["name_en"]} {r["start"]}–{r["end"] or "present"}')
        else:
            fr = lr = None
            flags.append('no rulers')
        rows.append({
            'polity_id': pid, 'label_en': label[pid],
            'label_zh': p['name_zh'] + (f'（{p["qualifier_zh"]}）' if p['qualifier_zh'] else ''),
            'region': p['region_id'][4:] + (f' / {p["region2_id"][4:]}' if p['region2_id'] else ''),
            'codes': p['present_day_codes'], 'tier': p['evidence_tier'], 'spans': spans_txt, 'precision': prec,
            'span_source': '; '.join(s['source'] for s in sp if s['source']),
            'phases': PH[pid], 'rulers': len(rs),
            'first_ruler': f'{fr["name_en"]} {fr["start"]}–{fr["end"]}' if fr else '',
            'last_ruler': f'{lr["name_en"]} {lr["start"]}–{lr["end"] or "present"}' if lr else '',
            'ruler_check': '; '.join(flags), 'out_of_span': '; '.join(oos), 'ruler_gaps': ruler_gaps(sp, rs),
            'pred_candidates': candidates(pid, 'pred'), 'succ_candidates': candidates(pid, 'succ'),
            'relations': '; '.join(rel[pid]), 'lineage': f'{p["lineage_id"]} {lin.get(p["lineage_id"], "")}'.strip(),
            'unions': '; '.join(unions[pid]), 'names': '; '.join(names[pid]),
            **{c: '' for c in PROPOSAL}})
    out = a.out or os.path.join(a.repo, '..', 'notes', 'review')
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, fname)
    with open(path, 'w', encoding='utf-8-sig', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator='\n')
        w.writeheader(); w.writerows(rows)
    n_flag = sum(1 for r in rows if r['ruler_check'] or r['out_of_span'])
    print(f'{path}: {len(rows)} polities; {n_flag} with ruler-date flags; '
          f'{sum(1 for r in rows if r["pred_candidates"] or r["succ_candidates"])} with link candidates')


# ------------------------------------------------------------------ Stage 3 (S83 D5, S84)
DIMS = ('dur', 'area', 'pop', 'econ', 'mil', 'cult', 'tech', 'gov', 'soc')
STEP = {g: i for i, g in enumerate('DCBAS')}
AREA_T, POP_T = (1e7, 3e6, 1e6, 1e5), (1e8, 3e7, 1e7, 3e6)          # as validate.py (standards §9)
KEEP_P = ['batch', 'xuhui_check', 'xuhui_note']
KEEP_PH = ['batch', 'legacy_grades', 'xuhui_check', 'xuhui_note']


def _read_sheet(path):
    if not os.path.exists(path):
        return []
    with open(path, encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))


def _write_sheet(path, cols, rows):
    with open(path, 'w', encoding='utf-8-sig', newline='') as f:
        w = csv.DictWriter(f, fieldnames=cols, lineterminator='\n', extrasaction='ignore')
        w.writeheader(); w.writerows(rows)


def _yr(v, present):
    return int(v) if v else present


def _near(value, limits):
    return any(abs(value - t) <= 0.1 * t for t in limits)


def stage3(a):
    if a.target not in STAGE3_GROUPS:
        sys.exit('--stage3 needs a Stage 3 group, G01…G20')
    slug, regs = STAGE3_GROUPS[a.target]
    out = a.out or os.path.join(a.repo, '..', 'notes', 'review')
    os.makedirs(out, exist_ok=True)
    present = datetime.date.today().year
    P = [p for p in load(a.repo, 'polities') if p['region_id'] in regs]
    ids = {p['polity_id'] for p in P}
    spans = collections.defaultdict(list)
    for s_ in load(a.repo, 'spans'):
        if s_['polity_id'] in ids:
            spans[s_['polity_id']].append(s_)
    phases = sorted((r for r in load(a.repo, 'phases') if r['polity_id'] in ids), key=lambda r: r['phase_id'])
    rat = {r['scope_id']: r for r in load(a.repo, 'ratings')}
    mea = {r['scope_id']: r for r in load(a.repo, 'measures')}
    attrs = collections.defaultdict(list)
    for r in load(a.repo, 'polity_attributes'):
        if r['polity_id'] in ids:
            attrs[r['polity_id']].append(r)
    ev = collections.Counter(r['polity_id'] for r in load(a.repo, 'event_polities'))
    fl = collections.Counter(r['polity_id'] for r in load(a.repo, 'flags'))
    cw = collections.defaultdict(list)
    for r in load(a.repo, 'crosswalk_cliopatria'):
        cw[r['polity_id']].append(f'{r["cliopatria_name"]} ({r["relation"]})')
    # S85 (standards v1.34 §10 S6): independent date check against Cliopatria, and the Seshat polities it links to
    screen_path = os.path.join(a.repo, '..', 'notes', 'review', 'A7-coverage-candidates.csv')
    clio = {r['cliopatria_name']: r for r in _read_sheet(screen_path)}
    cw_same = collections.defaultdict(list)
    for r in load(a.repo, 'crosswalk_cliopatria'):
        if r['relation'] == 'same':
            cw_same[r['polity_id']].append(r['cliopatria_name'])
    matched = collections.defaultdict(list)
    for n, r in clio.items():
        if r.get('status') == 'matched' and r.get('best_polity_id'):
            matched[r['best_polity_id']].append(n)
    with open(os.path.join(a.repo, 'docs', 'rating-rubric.md'), encoding='utf-8') as f:
        anchors = set(re.findall(r'P\d{5}-\d{2}', f.read()))
    assign = {}
    for item in a.assign:
        b, _, lst = item.partition(':')
        for pid in filter(None, lst.split(',')):
            if pid not in ids:
                sys.exit(f'--assign: {pid} is not in {a.target}')
            assign[pid] = b

    p_path = os.path.join(out, f'S3-{a.target}-polities.csv')
    ph_path = os.path.join(out, f'S3-{a.target}-phases.csv')
    fc = {r['polity_id']: r for r in _read_sheet(os.path.join(out, f'S3-{a.target}-flag-check.csv'))}   # S100a
    old_p = {r['polity_id']: r for r in _read_sheet(p_path)}
    old_ph_rows = _read_sheet(ph_path)
    old_ph = {r['phase_id']: r for r in old_ph_rows}

    def grades_of(scope):
        r = rat.get(scope)
        return ' '.join(r[d] or '-' for d in DIMS) if r else ''

    def legacy_for(ph):
        if ph['phase_id'] in old_ph and old_ph[ph['phase_id']].get('legacy_grades'):
            return old_ph[ph['phase_id']]['legacy_grades']
        r = rat.get(ph['phase_id'])
        if r and r['method'] == 'legacy':
            return grades_of(ph['phase_id'])
        rp = rat.get(ph['polity_id'])                 # legacy data: one polity-level ratings row, no phase rows
        if not r and rp and rp['method'] == 'legacy' and not any(o['polity_id'] == ph['polity_id'] for o in old_ph_rows):
            return grades_of(ph['polity_id'])
        s0, e0, best = int(ph['start']), _yr(ph['end'], present), (0, '')
        for o in old_ph_rows:                       # re-cut phase: legacy grades of the old phase it overlaps most
            if o['polity_id'] == ph['polity_id'] and o.get('legacy_grades') and o['start']:
                ov = min(e0, _yr(o['end'], present)) - max(s0, int(o['start']))
                if ov > best[0]:
                    best = (ov, o['legacy_grades'])
        return best[1]

    # ---- phases
    # S88: ruler rows (and how many carry a source) and the estimated phase count after re-phasing, for batch sizing
    rul_n, rul_src = collections.Counter(), collections.Counter()
    for r in load(a.repo, 'rulers'):
        rul_n[r['polity_id']] += 1
        rul_src[r['polity_id']] += 1 if r['source'] else 0
    ph_rows, by_pol = [], collections.defaultdict(list)
    lab = {p['polity_id']: p['name_en'] + (f' ({p["qualifier_en"]})' if p['qualifier_en'] else '') for p in P}
    for ph in phases:
        pid, sid = ph['polity_id'], ph['phase_id']
        s0, e0 = int(ph['start']), _yr(ph['end'], present)
        gov = sorted({x['value_id'] for x in attrs[pid] if x['attribute'] == 'government_type'
                      and _yr(x['start'] or str(s0), present) <= e0 and _yr(x['end'], present) >= s0})
        m, r = mea.get(sid, {}), rat.get(sid)
        legacy = legacy_for(ph)
        flags = []
        if r:
            g = {d: r[d] for d in DIMS}
            s_dims = [d for d in DIMS if g[d] == 'S']
            if s_dims:
                flags.append('S: ' + ','.join(s_dims))
            # S87 D9: the two-step test compares polity envelopes (legacy grades exist only per polity); see the polity sheet
            if any((r.get(f'{d}_why_en') or '').startswith('Limited evidence') for d in DIMS):
                flags.append('G5 default')
        if sid in anchors:
            flags.append('anchor')
        if m.get('area_kkm2') and _near(float(m['area_kkm2']) * 1e3, AREA_T):
            flags.append('area borderline')
        if m.get('population_m') and _near(float(m['population_m']) * 1e6, POP_T):
            flags.append('population borderline')
        row = {'phase_id': sid, 'polity_id': pid, 'polity': lab[pid], 'batch': assign.get(pid) or old_p.get(pid, {}).get('batch', ''),
               'start': ph['start'], 'end': ph['end'], 'name_en': ph['name_en'], 'name_zh': ph['name_zh'],
               'note_zh': 'yes' if ph['note_zh'] else 'no', 'government_type': ';'.join(gov),
               'area_kkm2': m.get('area_kkm2', ''), 'area_year': m.get('area_year', ''), 'area_method': m.get('area_method', ''),
               'population_m': m.get('population_m', ''), 'population_year': m.get('population_year', ''),
               'grades': grades_of(sid), 'method': r['method'] if r else '', 'rubric': r['rubric_version'] if r else '',
               'legacy_grades': legacy, 'flags': '; '.join(flags)}
        for k in ('xuhui_check', 'xuhui_note'):
            row[k] = old_ph.get(sid, {}).get(k, '')
        ph_rows.append(row); by_pol[pid].append(row)
    dropped = [k for k in old_ph if k not in {r['phase_id'] for r in ph_rows}]

    # ---- polities
    p_rows = []
    for p in sorted(P, key=lambda p: (min(int(s_['start']) for s_ in spans[p['polity_id']]), p['polity_id'])):
        pid = p['polity_id']
        sp = sorted(spans[pid], key=lambda s_: int(s_['span_no']))
        areas = [float(r['area_kkm2']) for r in by_pol[pid] if r['area_kkm2']] or \
            ([float(mea[pid]['area_kkm2'])] if mea.get(pid, {}).get('area_kkm2') else [])      # legacy: polity-level row
        pops = [float(r['population_m']) for r in by_pol[pid] if r['population_m']] or \
            ([float(mea[pid]['population_m'])] if mea.get(pid, {}).get('population_m') else [])
        row = {'polity_id': pid, 'label': lab[pid], 'batch': assign.get(pid) or old_p.get(pid, {}).get('batch', ''),
               'tier': p['evidence_tier'], 'start': sp[0]['start'], 'end': sp[-1]['end'], 'spans': len(sp),
               'phases': len(by_pol[pid]), 'phases_est': phases_est(p, sp, by_pol[pid], present),
               'rulers': rul_n[pid], 'rulers_sourced': rul_src[pid],
               'phases_no_zh_note': sum(1 for r in by_pol[pid] if r['note_zh'] == 'no'),
               'government_types': ';'.join(sorted({x['value_id'] for x in attrs[pid] if x['attribute'] == 'government_type'})),
               'capitals_seat': ';'.join(dict.fromkeys(x['value_id'] for x in attrs[pid] if x['attribute'] == 'capital' and x['role'] in ('seat', 'symbolic'))),
               'attributes_unsourced': sum(1 for x in attrs[pid] if not x['source']),
               'codes': p['present_day_codes'], 'area_peak_kkm2': f'{max(areas):g}' if areas else '',
               'population_peak_m': f'{max(pops):g}' if pops else '', 'events': ev[pid], 'flags': fl[pid],
               'flag_check': (fc[pid]['result'] + ' (' + fc[pid]['checked'] + ')') if pid in fc else '',
               'cliopatria': '; '.join(cw[pid]), 'wikidata': p.get('wikidata', ''), 'enwiki': p.get('enwiki', ''),
               'grade_flags': sum(1 for r in by_pol[pid] if r['flags'])}
        # S87 D9: envelope of the graded phases against the legacy envelope (the polity-level legacy row, kept in legacy_grades)
        gr = [r['grades'].split() for r in by_pol[pid] if r['grades'] and r['method'] not in ('', 'legacy')]
        lg = next((r['legacy_grades'].split() for r in by_pol[pid] if r['legacy_grades']), None)
        env = [max((g[i] for g in gr), key=lambda x: STEP.get(x, -1)) for i in range(len(DIMS))] if gr else None
        row['envelope'] = ' '.join(env) if env else ''
        row['legacy_envelope'] = ' '.join(lg) if lg else ''
        big = [f'{DIMS[i]} {lg[i]}→{env[i]}' for i in range(3, len(DIMS))
               if env and lg and lg[i] in STEP and env[i] in STEP and abs(STEP[lg[i]] - STEP[env[i]]) >= 2]
        row['envelope_flags'] = ('≥2 steps: ' + ', '.join(big)) if big else ''
        ents = [clio[n] for n in (cw_same[pid] or matched[pid]) if n in clio]
        if ents:
            c0, c1 = min(int(e['start']) for e in ents), max(int(e['end']) for e in ents)
            o0, o1 = int(sp[0]['start']), _yr(sp[-1]['end'], present)
            c1 = present if c1 >= 2024 else c1                  # Cliopatria v0.21 ends in 2024 = present
            diffs = [f'start {c0 - o0:+d}' if abs(c0 - o0) > 25 else '', f'end {c1 - o1:+d}' if abs(c1 - o1) > 25 else '']
            row['cliopatria_years'] = f'{c0}–{c1}' + ('' if cw_same[pid] else ' (screen match)')
            row['date_check'] = '; '.join(x for x in diffs if x)
            row['seshat_ids'] = ';'.join(sorted({x for e in ents for x in (e.get('seshat_ids') or '').split(';') if x}))
        else:
            row['cliopatria_years'] = row['date_check'] = row['seshat_ids'] = ''
        for k in ('xuhui_check', 'xuhui_note'):
            row[k] = old_p.get(pid, {}).get(k, '')
        p_rows.append(row)
    for r in ph_rows:                                   # phase rows follow the polity's batch
        r['batch'] = next((x['batch'] for x in p_rows if x['polity_id'] == r['polity_id']), r['batch'])

    _write_sheet(p_path, list(p_rows[0]) if p_rows else ['polity_id'], p_rows)
    ph_cols = ['phase_id', 'polity_id', 'polity', 'batch', 'start', 'end', 'name_en', 'name_zh', 'note_zh', 'government_type',
               'area_kkm2', 'area_year', 'area_method', 'population_m', 'population_year', 'grades', 'method', 'rubric',
               'legacy_grades', 'flags', 'xuhui_check', 'xuhui_note']
    _write_sheet(ph_path, ph_cols, ph_rows)
    print(f'Wrote {p_path} ({len(p_rows)} polities) and {ph_path} ({len(ph_rows)} phases; grades in the order '
          f'{" ".join(DIMS)}).' + (f' {len(dropped)} old phase rows dropped (re-phased): {", ".join(dropped[:10])}' if dropped else ''))


if __name__ == '__main__':
    main()
