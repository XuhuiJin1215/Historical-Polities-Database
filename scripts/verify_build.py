"""Stage 1 closing check: compare build.py output with what the legacy site shows.

Run: python scripts/verify_build.py --legacy <folder with legacy polities.csv, phases.csv> --build ../build/data --repo .
Compares, for every legacy polity: label, start/end, duration, Overall, peak phase score;
and Query by Year for EVERY year from the earliest start to the present (which polities appear, with which phase score).
Every difference is printed and must be explained by an agreed change (session reports S05–S09).
"""
import argparse, collections, csv, json, os, re, unicodedata

def clean(s):
    s = unicodedata.normalize('NFC', s or '').replace('‑', '-').replace(' ', ' ')
    return re.sub(r'\s+', ' ', s).strip()

def read(p):
    with open(p, encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--legacy', required=True); ap.add_argument('--build', required=True); ap.add_argument('--repo', default='.')
    a = ap.parse_args()
    lp, lph = read(os.path.join(a.legacy, 'polities.csv')), read(os.path.join(a.legacy, 'phases.csv'))
    index = {r['id']: r for r in json.load(open(os.path.join(a.build, 'index.json'), encoding='utf-8'))}
    meta = json.load(open(os.path.join(a.build, 'meta.json'), encoding='utf-8'))
    present = meta['present_year']
    xw = {int(r['legacy_row']): r['new_id'] for r in read(os.path.join(a.repo, 'migration/legacy_crosswalk.csv'))
          if r['legacy_file'] == 'polities.csv'}
    lab2id = {}
    diffs = collections.defaultdict(list)

    print(f'counts: legacy {len(lp)} polities / {len(lph)} phases; build {len(index)} polities / '
          f'{sum(len(r.get("phases", [])) for r in index.values())} phases')
    for i, r in enumerate(lp, start=2):
        pid = xw[i]; b = index[pid]
        old = clean(r['Political Entities']); lab2id[old] = pid
        if f"{b['en']} / {b['zh']}" != old.replace(' （', '（'):
            diffs['label'].append(f"{pid}: {old}  →  {b['en']} / {b['zh']}")
        s, e = int(r['Start']), int(r['End'])
        if b['start'] != s or (b.get('end') or present) != e:
            diffs['years'].append(f"{pid} {old}: {s}–{e} vs {b['start']}–{b.get('end')}")
        if b['duration'] != int(clean(r['Duration (year)'])):
            diffs['duration'].append(f"{pid} {old}: {r['Duration (year)'].strip()} → {b['duration']}")
        if b['overall'] != int(clean(r['Overall'])):
            diffs['overall'].append(f"{pid} {old}: {r['Overall'].strip()} → {b['overall']}")
    legacy_peak = collections.defaultdict(int)
    for r in lph:
        k = clean(r['Polity']).replace('Mauritius  /', 'Mauritius /')
        if k in lab2id:
            legacy_peak[lab2id[k]] = max(legacy_peak[lab2id[k]], int(r['Phase Score']))
    for pid, pk in legacy_peak.items():
        if index[pid].get('peak') != pk:
            diffs['peak'].append(f'{pid}: {pk} → {index[pid].get("peak")}')

    # Query by Year, every year
    leg = []
    for r in lph:
        k = clean(r['Polity'])
        pid = lab2id.get(k) or lab2id.get(k.replace('Kar-Kiya', 'Kar-Kiya'))
        if pid is None:
            for lbl, p in lab2id.items():
                if lbl.replace('‑', '-') == k:
                    pid = p
        leg.append((int(r['Phase Start']), int(r['Phase End']), pid, int(r['Phase Score'])))
    new = [(ph[0], ph[1] if ph[1] is not None else present, pid, ph[2]) for pid, b in index.items() for ph in b.get('phases', [])]
    lo = min(x[0] for x in leg + new)
    qdiff = collections.defaultdict(list)          # (pid, kind) -> years
    for y in range(lo, present + 1):
        if y == 0:
            continue
        L = collections.Counter((p, sc) for s, e, p, sc in leg if s <= y <= e)
        N = collections.Counter((p, sc) for s, e, p, sc in new if s <= y <= e)
        for k in (L - N):
            qdiff[(k[0], 'only legacy', k[1])].append(y)
        for k in (N - L):
            qdiff[(k[0], 'only new', k[1])].append(y)
    for (pid, kind, sc), ys in sorted(qdiff.items()):
        runs, start = [], ys[0]
        for p_, c in zip(ys, ys[1:] + [None]):
            if c != p_ + 1:
                runs.append(f'{start}' if start == p_ else f'{start}..{p_}'); start = c
        diffs['query by year'].append(f"{pid} {index[pid]['en']}: phase score {sc} {kind} in {', '.join(runs)}")

    print(f'years checked: {lo}..{present} ({present - lo} years)')
    for k in ('label', 'years', 'duration', 'overall', 'peak', 'query by year'):
        print(f'\n{k}: {len(diffs[k])} difference(s)')
        for d in diffs[k]:
            print('  ', d)

if __name__ == '__main__':
    main()
