"""Stage 3 closing check (C12, S385): compare today's data with Stage 2 (the `Stage-2` tag on GitHub, S67).

Run (from the repo root):
    git clone --depth 1 --branch Stage-2 https://github.com/XuhuiJin1215/Historical-Polities-Database ../stage2
    python scripts/compare_stage2.py --stage2 ../stage2 [--repo .] [--out diffs.csv]

Reads CSVs only (no code from the Stage 2 checkout is run). Every Stage 2 polity is followed through
`retired_ids.csv` to the polity that carries it now (kept, merged into, or removed). For each kept polity it compares
the label (name and qualifier, EN and 中文), start and end (spans), number of spans, present-day codes, phases
(count and dates) and ruler rows; polities added in Stage 3 are listed as new. Each difference must be matched by a
logged operation of a fitting kind on that polity (or a polity merged into it) in a Stage 3 session, i.e. a session
in today's `changes/log.csv` that is not in the Stage 2 log (a `delete_row` counts only for its own table);
otherwise it is reported as UNEXPLAINED. Exit code 1 if anything is unexplained.
Ratings are not compared cell by cell: Stage 2 kept one legacy rating per polity, Stage 3 rated every phase
(rubric v2.1 → v3.2); the check is that every phase has a rating row written by a Stage 3 session.
"""
import argparse, collections, csv, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import changelog                              # S449: the change log in parts (an old checkout's log.csv too)

csv.field_size_limit(10 ** 9)
PID = re.compile(r'P\d{5}')

def read(p):
    with open(p, encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))

FIT = {
    'label':   {'set_polity', 'relabel', 'merge', 'split', 'add_polity', 'set_name'},
    'years':   {'set_span', 'add_gap', 'join_spans', 'add_span', 'merge', 'split', 'add_polity', 'delete_row:spans'},
    'spans':   {'set_span', 'add_gap', 'join_spans', 'add_span', 'merge', 'split', 'add_polity', 'delete_row:spans'},
    'codes':   {'set_polity', 'codes', 'merge', 'split', 'add_polity'},
    'phases':  {'add_phase', 'set_phase', 'split_phase', 'rekey_phase', 'delete_row:phases', 'merge', 'split', 'add_polity',
                'set_span', 'add_gap', 'join_spans'},
    'rulers':  {'add_ruler', 'delete_ruler', 'move_ruler', 'merge', 'split', 'add_polity', 'delete_row:rulers'},
    'ratings': {'set_rating', 'set_grade', 'add_phase', 'split_phase', 'rekey_phase', 'add_polity', 'merge', 'split'},
}

def summarise(repo):
    pol = {r['polity_id']: r for r in read(os.path.join(repo, 'data/polities.csv'))}
    spans = collections.defaultdict(list)
    for r in read(os.path.join(repo, 'data/spans.csv')):
        spans[r['polity_id']].append(r)
    phases = collections.defaultdict(list)
    for r in read(os.path.join(repo, 'data/phases.csv')):
        phases[r['polity_id']].append((r['start'], r['end']))
    rulers = collections.Counter(r['polity_id'] for r in read(os.path.join(repo, 'data/rulers.csv')))
    out = {}
    for pid, p in pol.items():
        sp = spans[pid]
        starts = [int(s['start']) for s in sp if s['start'] != '']
        ends = [s['end'] for s in sp]
        end = '' if '' in ends else max((int(e) for e in ends), default='')
        out[pid] = dict(
            label=f"{p['name_en']}{' (' + p['qualifier_en'] + ')' if p['qualifier_en'] else ''} / "
                  f"{p['name_zh']}{'（' + p['qualifier_zh'] + '）' if p['qualifier_zh'] else ''}",
            years=f"{min(starts) if starts else ''}–{end}", spans=len(sp), codes=p['present_day_codes'],
            phases=';'.join(f'{s}–{e}' for s, e in sorted(phases[pid], key=lambda x: int(x[0]))),
            n_phases=len(phases[pid]), rulers=rulers[pid])
    return out

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--stage2', required=True); ap.add_argument('--repo', default='.'); ap.add_argument('--out', default='')
    a = ap.parse_args()
    s2_sessions = {r['session'] for r in changelog.read_all(a.stage2)}
    ops = collections.defaultdict(lambda: collections.defaultdict(set))       # pid -> op -> Stage 3 sessions
    for r in changelog.read_all(a.repo):
        if r['session'] in s2_sessions or r['op'].startswith('verify'):
            continue
        op = r['op']
        if op == 'delete_row':                        # a deleted row explains a difference only in its own table
            op += ':' + (r['detail'].split(' ', 1)[0].rstrip(':') if r['detail'] else '')
        for pid in set(PID.findall(r['ids'] + ' ' + r['detail'])):
            ops[pid][op].add(r['session'])
    retired = {r['id']: r for r in read(os.path.join(a.repo, 'data/retired_ids.csv'))}
    old, new = summarise(a.stage2), summarise(a.repo)
    rated = {r['scope_id'] for r in read(os.path.join(a.repo, 'data/ratings.csv'))}
    all_phases = [r['phase_id'] for r in read(os.path.join(a.repo, 'data/phases.csv'))]

    def resolve(pid):
        chain = []
        while pid in retired and pid not in new:
            chain.append(pid)
            pid = retired[pid]['replaced_by']
            if not pid:
                return None, chain
        return pid, chain

    def why(pids, kind):
        s = set()
        for p in pids:
            for op, ss in ops.get(p, {}).items():
                if kind == 'any' or op in FIT[kind]:
                    s |= ss
        return ';'.join(sorted(s, key=lambda x: (int(re.sub(r'\D', '', x) or 0), x)))

    rows, status = [], collections.Counter()
    absorbed = collections.defaultdict(list)
    for k in retired:
        cur, _ = resolve(k)
        if cur:
            absorbed[cur].append(k)
    for pid, o in sorted(old.items()):
        cur, chain = resolve(pid)
        if cur is None:
            status['removed'] += 1
            rows.append(dict(kind='removed', stage2_id=pid, id='', old=o['label'], new='',
                             explained_by=why([pid] + chain, 'any') or 'UNEXPLAINED',
                             note=retired[chain[-1]]['reason_en'] if chain else ''))
            continue
        if cur != pid:
            status['merged'] += 1
            rows.append(dict(kind='merged', stage2_id=pid, id=cur, old=o['label'], new=new[cur]['label'],
                             explained_by=why([pid, cur] + chain, 'any') or 'UNEXPLAINED', note=retired[chain[0]]['reason_en']))
            continue
        status['kept'] += 1
        n = new[cur]
        for kind in ('label', 'years', 'spans', 'codes', 'phases', 'rulers'):
            if str(o[kind]) != str(n[kind]):
                ov, nv = (o['n_phases'], n['n_phases']) if kind == 'phases' and o['n_phases'] != n['n_phases'] else (o[kind], n[kind])
                rows.append(dict(kind=kind, stage2_id=pid, id=cur, old=ov, new=nv,
                                 explained_by=why([cur] + absorbed[cur], kind) or 'UNEXPLAINED', note=n['label']))
    for pid in sorted(set(new) - set(old)):
        rows.append(dict(kind='new', stage2_id='', id=pid, old='', new=new[pid]['label'],
                         explained_by=why([pid], 'any') or 'UNEXPLAINED', note=''))
    unrated = [p for p in all_phases if p not in rated]
    for p in unrated:
        rows.append(dict(kind='ratings', stage2_id='', id=p, old='', new='no rating row', explained_by='UNEXPLAINED', note=''))
    s3_rated = sum(1 for p in all_phases if why([p[:6]], 'ratings'))

    kinds = collections.Counter(r['kind'] for r in rows)
    unexpl = [r for r in rows if r['explained_by'] == 'UNEXPLAINED']
    print(f'Stage 2: {len(old)} polities, {sum(x["n_phases"] for x in old.values())} phases, {sum(x["rulers"] for x in old.values())} rulers; '
          f'now: {len(new)} polities, {sum(x["n_phases"] for x in new.values())} phases, {sum(x["rulers"] for x in new.values())} rulers')
    print('Stage 2 polities:', dict(status), '| new polities:', kinds['new'])
    print('differences by kind:', dict(kinds))
    print(f'phases with a rating row: {len(all_phases) - len(unrated)} of {len(all_phases)}; '
          f'phases of polities rated by a Stage 3 session: {s3_rated}')
    print('UNEXPLAINED:', len(unexpl))
    for r in unexpl[:50]:
        print('  ', r)
    if a.out:
        with open(a.out, 'w', encoding='utf-8', newline='') as f:
            w = csv.DictWriter(f, fieldnames=['kind', 'stage2_id', 'id', 'old', 'new', 'explained_by', 'note'])
            w.writeheader(); w.writerows(rows)
    return 1 if unexpl else 0

if __name__ == '__main__':
    sys.exit(main())
