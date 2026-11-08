"""Make a review sheet for a Stage 2 regional pass (one row per polity).

Usage (from the repo root):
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
NEAR = 5          # years between one polity's end and another's start to suggest a link
FIT = 2           # years of slack before a first/last-ruler mismatch is flagged
GAP = 3           # years without any ruler inside a span that are flagged as a possible interruption (S14)
PROPOSAL = ['decision', 'start_new', 'end_new', 'start_precision', 'end_precision', 'certainty', 'source',
            'region_new', 'codes_new', 'tier_new', 'relations_new', 'lineage_new', 'names_new', 'rulers_action', 'comment']


def load(repo, name):
    with open(os.path.join(repo, 'data', name + '.csv'), encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('target', nargs='?', help='group (G01…G10) or region id (reg.…)')
    ap.add_argument('--repo', default='.')
    ap.add_argument('--out', default=None, help='output folder (default ../notes/review)')
    ap.add_argument('--list', action='store_true')
    a = ap.parse_args()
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


if __name__ == '__main__':
    main()
