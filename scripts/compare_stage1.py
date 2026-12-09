"""Stage 2 closing check (C6): compare today's build with Stage 1, i.e. with the legacy site's CSVs, which the Stage 1
build reproduced except for the 90 differences explained in S10 (52 labels, 30 era-crossing durations, 1 Overall,
7 Query-by-Year rows).

Run: python scripts/compare_stage1.py --legacy <folder with legacy polities.csv, phases.csv> --build ../build/data
                                      --repo . [--out diffs.csv]

Every legacy polity is followed through `retired_ids.csv` to the polity that carries it now (kept, merged into,
or removed). For each one it compares label, start/end, duration, Overall, peak phase score and present-day codes,
and Query by Year for every year. Each difference is explained by the Stage 2 sessions that logged a change to that
polity in `changes/log.csv` (S11–); a difference with no such entry is reported as UNEXPLAINED unless it is one of
the Stage 1 kinds agreed in S05–S10 (label fixes, one year less for BCE→CE spans).
"""
import argparse, collections, csv, json, os, re, sys, unicodedata
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import changelog                              # S449: the change log in parts (an old checkout's log.csv too)

def clean(s):
    s = unicodedata.normalize('NFC', s or '').replace('‑', '-').replace(' ', ' ')
    return re.sub(r'\s+', ' ', s).strip()

def read(p):
    with open(p, encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))

PID = re.compile(r'P\d{5}')

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--legacy', required=True); ap.add_argument('--build', required=True)
    ap.add_argument('--repo', default='.'); ap.add_argument('--out', default='')
    a = ap.parse_args()
    lp, lph = read(os.path.join(a.legacy, 'polities.csv')), read(os.path.join(a.legacy, 'phases.csv'))
    index = {r['id']: r for r in json.load(open(os.path.join(a.build, 'index.json'), encoding='utf-8'))}
    present = json.load(open(os.path.join(a.build, 'meta.json'), encoding='utf-8'))['present_year']
    xw = {int(r['legacy_row']): r['new_id'] for r in read(os.path.join(a.repo, 'migration/legacy_crosswalk.csv'))
          if r['legacy_file'] == 'polities.csv'}
    retired = {r['id']: r for r in read(os.path.join(a.repo, 'data/retired_ids.csv'))}
    # Each kind of difference must be matched by a logged operation of a fitting kind on that polity (or on a polity
    # merged into it). 'any' = every non-verifying operation.
    FIT = {'label': {'set_polity', 'relabel', 'merge', 'split', 'add_polity'},
           'years': {'set_span', 'add_gap', 'join_spans', 'add_span', 'merge', 'split', 'add_polity'},
           'duration': {'set_span', 'add_gap', 'join_spans', 'add_span', 'merge', 'split', 'add_polity'},
           'overall': {'set_grade', 'set_measure', 'set_phase', 'split_phase', 'delete_row', 'rekey_phase', 'set_span',
                       'add_gap', 'join_spans', 'add_span', 'merge', 'split', 'add_polity', 'add_phase'},
           'codes': {'set_polity', 'codes', 'merge', 'split', 'add_polity'}}
    sessions = collections.defaultdict(lambda: collections.defaultdict(set))   # pid -> op -> sessions
    for r in changelog.read_all(a.repo):
        if r['op'].startswith('verify'):
            continue
        for pid in set(PID.findall(r['ids'] + ' ' + r['detail'])):
            sessions[pid][r['op']].add(r['session'])

    def resolve(pid):
        seen = []
        while pid in retired:
            seen.append(pid)
            nxt = retired[pid]['replaced_by']
            if not nxt:
                return None, seen
            pid = nxt
        return pid, seen

    def why(*pids, kind='any'):
        s = set()
        for p in pids:
            for op, ss in sessions.get(p, {}).items():
                if kind == 'any' or op in FIT[kind]:
                    s |= ss
        return ';'.join(sorted(s, key=lambda x: (int(re.sub(r'\D', '', x)), x)))

    rows, lab2id, status = [], {}, collections.Counter()
    for i, r in enumerate(lp, start=2):
        old_id = xw[i]; old = clean(r['Political Entities'])
        cur, chain = resolve(old_id)
        lab2id[old] = cur
        if cur is None:
            status['removed'] += 1
            rows.append(dict(kind='removed', legacy=old, old_id=old_id, new_id='', old='', new='',
                             explained_by=why(old_id, *chain), note=retired[chain[-1]]['reason_en']))
            continue
        if cur != old_id:
            status['merged'] += 1
            rows.append(dict(kind='merged', legacy=old, old_id=old_id, new_id=cur, old='', new=index[cur]['en'],
                             explained_by=why(old_id, *chain), note=retired[chain[0]]['reason_en']))
            continue
        status['kept'] += 1
        b = index[cur]
        merged_in = [k for k, v in retired.items() if resolve(k)[0] == cur]
        def diff(kind, o, n, stage1_ok=False):
            e = why(cur, *merged_in, kind=kind) or ('Stage 1 (S05–S10)' if stage1_ok else 'UNEXPLAINED')
            rows.append(dict(kind=kind, legacy=old, old_id=old_id, new_id=cur, old=o, new=n, explained_by=e, note=''))
        if f"{b['en']} / {b['zh']}" != old.replace(' （', '（'):
            diff('label', old, f"{b['en']} / {b['zh']}", stage1_ok=True)
        s, e = int(r['Start']), int(r['End'])
        if b['start'] != s or (b.get('end') or present) != e:
            diff('years', f'{s}–{e}', f"{b['start']}–{b.get('end') or present}")
        dur = int(clean(r['Duration (year)']))
        if b['duration'] != dur:
            diff('duration', dur, b['duration'], stage1_ok=(s < 0 < e and b['duration'] == dur - 1))
        if b['overall'] != int(clean(r['Overall'])):
            diff('overall', clean(r['Overall']), b['overall'], stage1_ok=(cur == 'P00132'))
        old_codes = clean(r['Code']).replace(' ', '')
        if old_codes and ';'.join(b.get('countries') or []) != old_codes:
            diff('codes', old_codes, ';'.join(b.get('countries') or []))
    new_ids = sorted(set(index) - {xw[i] for i in xw})
    for p in new_ids:
        rows.append(dict(kind='new', legacy='', old_id='', new_id=p, old='', new=index[p]['en'], explained_by=why(p) or 'UNEXPLAINED', note=''))

    # peak phase score and Query by Year (legacy phases mapped to the polity that carries them now)
    leg = []
    for r in lph:
        k = clean(r['Polity'])
        pid = lab2id.get(k)
        if pid is None:
            for lbl, p in lab2id.items():
                if lbl.replace(' （', '（') == k.replace(' （', '（'):
                    pid = p
        leg.append((int(r['Phase Start']), int(r['Phase End']), pid, int(r['Phase Score'])))
    new = [(ph[0], ph[1] if ph[1] is not None else present, pid, ph[2]) for pid, b in index.items() for ph in b.get('phases', [])]
    qby = collections.defaultdict(int)                          # pid -> years with a difference
    years_diff = 0
    for y in range(min(x[0] for x in leg + new), present + 1):
        if y == 0:
            continue
        L = collections.Counter((p, sc) for s, e, p, sc in leg if s <= y <= e and p)
        N = collections.Counter((p, sc) for s, e, p, sc in new if s <= y <= e)
        d = (L - N) + (N - L)
        if d:
            years_diff += 1
        for p in {k[0] for k in d}:
            qby[p] += 1
        Lp = {s for s, e, p, sc in leg if s <= y <= e and p}
    for p, n in sorted(qby.items()):
        rows.append(dict(kind='query_by_year', legacy='', old_id='', new_id=p, old='', new=f'{n} years differ',
                         explained_by=why(p) or 'UNEXPLAINED', note=index[p]['en']))

    kinds = collections.Counter(r['kind'] for r in rows)
    unexpl = [r for r in rows if r['explained_by'] == 'UNEXPLAINED']
    print(f'legacy {len(lp)} polities / {len(lph)} phases; build {len(index)} polities / {len(new)} phases; present {present}')
    print('legacy polities:', dict(status), '| new polities:', len(new_ids))
    print('differences by kind:', dict(kinds))
    print('years with any Query-by-Year difference:', years_diff)
    print('UNEXPLAINED:', len(unexpl))
    for r in unexpl[:50]:
        print('  ', r)
    if a.out:
        with open(a.out, 'w', encoding='utf-8', newline='') as f:
            w = csv.DictWriter(f, fieldnames=['kind', 'legacy', 'old_id', 'new_id', 'old', 'new', 'explained_by', 'note'])
            w.writeheader(); w.writerows(rows)

if __name__ == '__main__':
    main()
